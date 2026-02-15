# app.py
"""
Streamlit Dashboard pour Stock Breakout Finder.
Lance avec: streamlit run app.py
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
from datetime import datetime

from src.config import StockBreakoutConfig
from src.providers import YFinanceProvider
from src.signals import build_signals
from src.scanner import rank
from src.backtest import run_backtest, backtest_summary

# ═══════════════════════════════════════════════════
# PAGE CONFIG
# ═══════════════════════════════════════════════════
st.set_page_config(
    page_title="US Breakout Desk",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ═══════════════════════════════════════════════════
# CUSTOM CSS
# ═══════════════════════════════════════════════════
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
    }
    .metric-card {
        background: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════════════
st.markdown('<div class="main-header">🖥️ US Stock Breakout Desk</div>', unsafe_allow_html=True)
st.markdown("**Multi-Timeframe Breakout Scanner** • Powered by yfinance")

# Tabs
tab1, tab2, tab3 = st.tabs(["📡 Live Scanner", "📋 Watchlist", "📊 Backtesting"])

# ═══════════════════════════════════════════════════
# TAB 1: LIVE SCANNER
# ═══════════════════════════════════════════════════
with tab1:
    # SIDEBAR
    st.sidebar.header("⚙️ Scanner Configuration")
    
    tickers_input = st.sidebar.text_area(
        "Tickers (un par ligne ou séparés par virgule)",
        "AAPL\nMSFT\nNVDA\nTSLA\nAMZN\nMETA\nGOOGL",
        height=150
    )
    
    st.sidebar.divider()
    
    col1, col2 = st.sidebar.columns(2)
    with col1:
        selected_short_tf = st.multiselect(
            "Short TF",
            ["5m", "15m", "60m"],
            default=["15m", "60m"]
        )
    with col2:
        selected_long_tf = st.multiselect(
            "Long TF",
            ["1d", "1wk"],
            default=["1d"]
        )
    
    st.sidebar.divider()
    
    st.sidebar.subheader("🕐 US Sessions")
    include_premarket = st.sidebar.checkbox("Premarket (04:00-09:30)", value=False)
    include_rth = st.sidebar.checkbox("RTH (09:30-16:00)", value=True)
    include_afterhours = st.sidebar.checkbox("After-hours (16:00-20:00)", value=False)
    
    st.sidebar.divider()
    
    st.sidebar.subheader("🎯 Breakout Params")
    min_break_pct = st.sidebar.slider("Min Breakout %", 0.0, 2.0, 0.1, 0.05) / 100
    lookback = st.sidebar.slider("Donchian Lookback", 20, 100, 55, 5)
    vol_mult = st.sidebar.slider("Volume Multiplier", 1.0, 3.0, 1.5, 0.1)
    
    st.sidebar.divider()
    
    auto_refresh = st.sidebar.checkbox("🔄 Auto-refresh (30s)", value=False)
    scan_button = st.sidebar.button("🔍 RUN SCAN", type="primary", use_container_width=True)
    
    # Auto refresh logic
    if auto_refresh:
        time.sleep(30)
        st.rerun()
    
    # ═══════════════════════════════════════════════════
    # SCAN EXECUTION
    # ═══════════════════════════════════════════════════
    if scan_button or auto_refresh:
        # Parse tickers
        tickers_raw = tickers_input.replace("\n", ",")
        tickers = [t.strip().upper() for t in tickers_raw.split(",") if t.strip()]
        
        if not tickers:
            st.error("⚠️ Veuillez entrer au moins un ticker")
            st.stop()
        
        if not selected_short_tf or not selected_long_tf:
            st.error("⚠️ Veuillez sélectionner au moins un timeframe court et long")
            st.stop()
        
        # Configuration
        cfg = StockBreakoutConfig()
        cfg.tickers = tickers
        cfg.short_tfs = selected_short_tf
        cfg.long_tfs = selected_long_tf
        cfg.include_premarket = include_premarket
        cfg.include_rth = include_rth
        cfg.include_afterhours = include_afterhours
        cfg.min_break_pct = min_break_pct
        cfg.lookback_break = lookback
        cfg.vol_mult = vol_mult
        
        provider = YFinanceProvider()
        tfs = sorted(set(cfg.short_tfs + cfg.long_tfs))
        
        # Scan progress
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        all_sigs = []
        
        for idx, ticker in enumerate(tickers):
            status_text.text(f"Scanning {ticker}... ({idx+1}/{len(tickers)})")
            progress_bar.progress((idx + 1) / len(tickers))
            
            try:
                bundle = provider.fetch(ticker, tfs, cfg.intraday_days, cfg.daily_years)
                sigs = build_signals(ticker, bundle.frames, cfg)
                all_sigs.extend(sigs)
            except Exception as e:
                st.warning(f"⚠️ {ticker} failed: {str(e)}")
        
        progress_bar.empty()
        status_text.empty()
        
        # Results
        ranked = rank(all_sigs)
        
        if not ranked:
            st.info("ℹ️ No breakout signals detected with current filters.")
            st.stop()
        
        # Convert to DataFrame
        df_results = pd.DataFrame([
            {
                "Ticker": s.ticker,
                "Direction": s.direction,
                "TF": s.tf,
                "Score": round(s.score, 2),
                "Break %": round(s.breakout_pct * 100, 2),
                "Entry": round(s.entry, 2),
                "Level": round(s.level, 2),
                "Volume": "✅" if s.vol_ok else "❌",
                "HTF": "✅" if s.htf_ok else "❌",
                "Reason": s.reason,
                "Timestamp": s.ts
            }
            for s in ranked
        ])
        
        # ═══════════════════════════════════════════════════
        # TOP SIGNALS CARDS
        # ═══════════════════════════════════════════════════
        st.subheader("🔥 Top Breakout Signals")
        
        cols = st.columns(min(4, len(df_results)))
        
        for i in range(min(4, len(df_results))):
            row = df_results.iloc[i]
            with cols[i]:
                direction_emoji = "🟢" if row["Direction"] == "LONG" else "🔴"
                st.metric(
                    label=f"{direction_emoji} {row['Ticker']} ({row['TF']})",
                    value=f"{row['Direction']}",
                    delta=f"{row['Break %']}%"
                )
                st.caption(f"Score: **{row['Score']}** | Entry: **${row['Entry']}**")
        
        st.divider()
        
        # ═══════════════════════════════════════════════════
        # SIGNALS TABLE
        # ═══════════════════════════════════════════════════
        st.subheader(f"📋 All Signals ({len(df_results)} detected)")
        
        st.dataframe(
            df_results,
            use_container_width=True,
            height=400,
            column_config={
                "Score": st.column_config.NumberColumn(format="%.2f"),
                "Break %": st.column_config.NumberColumn(format="%.2f%%"),
                "Entry": st.column_config.NumberColumn(format="$%.2f"),
                "Level": st.column_config.NumberColumn(format="$%.2f"),
            }
        )
        
        # Export CSV
        csv = df_results.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download Signals (CSV)",
            csv,
            f"breakout_signals_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
            "text/csv",
            key="download-csv"
        )
        
        st.divider()
        
        # ═══════════════════════════════════════════════════
        # CHART VISUALIZATION
        # ═══════════════════════════════════════════════════
        st.subheader("📈 Chart Visualization")
        
        selected_idx = st.selectbox(
            "Select a signal to visualize",
            range(len(df_results)),
            format_func=lambda i: f"{df_results.iloc[i]['Ticker']} - {df_results.iloc[i]['Direction']} ({df_results.iloc[i]['TF']})"
        )
        
        if selected_idx is not None:
            sig = ranked[selected_idx]
            
            # Fetch data for chart
            try:
                bundle = provider.fetch(sig.ticker, [sig.tf], cfg.intraday_days, cfg.daily_years)
                df_chart = bundle.frames[sig.tf]
                
                # Create candlestick chart
                fig = make_subplots(
                    rows=2, cols=1,
                    shared_xaxes=True,
                    vertical_spacing=0.03,
                    row_heights=[0.7, 0.3]
                )
                
                # Candlestick
                fig.add_trace(
                    go.Candlestick(
                        x=df_chart.index,
                        open=df_chart["open"],
                        high=df_chart["high"],
                        low=df_chart["low"],
                        close=df_chart["close"],
                        name="Price"
                    ),
                    row=1, col=1
                )
                
                # Breakout level
                fig.add_hline(
                    y=sig.level,
                    line_dash="dash",
                    line_color="red",
                    annotation_text=f"Breakout Level: ${sig.level:.2f}",
                    row=1, col=1
                )
                
                # Entry point
                fig.add_hline(
                    y=sig.entry,
                    line_dash="dot",
                    line_color="green",
                    annotation_text=f"Entry: ${sig.entry:.2f}",
                    row=1, col=1
                )
                
                # Volume
                fig.add_trace(
                    go.Bar(
                        x=df_chart.index,
                        y=df_chart["volume"],
                        name="Volume",
                        marker_color="rgba(100, 150, 200, 0.5)"
                    ),
                    row=2, col=1
                )
                
                fig.update_layout(
                    title=f"{sig.ticker} - {sig.tf} - {sig.direction}",
                    xaxis_rangeslider_visible=False,
                    height=700,
                    showlegend=False
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception as e:
                st.error(f"❌ Error loading chart: {str(e)}")

# ═══════════════════════════════════════════════════
# TAB 2: WATCHLIST
# ═══════════════════════════════════════════════════
with tab2:
    st.header("📋 Breakout Watchlist - Live Ranking")
    st.markdown("Real-time ranking of stocks on the verge of breaking out")
    
    # Configuration dans une expander
    with st.expander("⚙️ Watchlist Configuration", expanded=False):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            watchlist_tickers = st.text_area(
                "Tickers to Monitor",
                "AAPL\nMSFT\nNVDA\nTSLA\nAMZN\nMETA\nGOOGL\nAMD\nNFLX\nCOST",
                height=150
            )
        
        with col2:
            watch_short_tf = st.multiselect(
                "Timeframes",
                ["5m", "15m", "60m", "1d"],
                default=["15m", "60m"]
            )
            
            watch_direction_filter = st.selectbox(
                "Direction Filter",
                ["All", "LONG only", "SHORT only"]
            )
        
        with col3:
            watch_min_score = st.slider("Minimum Score", 0.0, 10.0, 3.0, 0.5)
            watch_top_n = st.slider("Show Top N", 5, 50, 20, 5)
            watch_auto_refresh = st.checkbox("Auto-refresh (30s)", value=False)
    
    # Scan button
    scan_watchlist_btn = st.button("🔍 SCAN WATCHLIST", type="primary", use_container_width=True)
    
    # Auto-refresh logic
    if watch_auto_refresh:
        time.sleep(30)
        st.rerun()
    
    if scan_watchlist_btn or watch_auto_refresh:
        # Parse tickers
        tickers_raw = watchlist_tickers.replace("\n", ",")
        tickers = [t.strip().upper() for t in tickers_raw.split(",") if t.strip()]
        
        if not tickers:
            st.error("⚠️ Please enter at least one ticker")
            st.stop()
        
        # Configuration
        cfg = StockBreakoutConfig()
        cfg.tickers = tickers
        cfg.short_tfs = watch_short_tf
        cfg.long_tfs = ["1d", "1wk"]
        cfg.include_rth = True
        
        provider = YFinanceProvider()
        tfs = sorted(set(cfg.short_tfs + cfg.long_tfs))
        
        # Scan with progress
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        all_sigs = []
        
        for idx, ticker in enumerate(tickers):
            status_text.text(f"📊 Scanning {ticker}... ({idx+1}/{len(tickers)})")
            progress_bar.progress((idx + 1) / len(tickers))
            
            try:
                bundle = provider.fetch(ticker, tfs, cfg.intraday_days, cfg.daily_years)
                sigs = build_signals(ticker, bundle.frames, cfg)
                all_sigs.extend(sigs)
            except Exception as e:
                pass  # Silent fail pour watchlist
        
        progress_bar.empty()
        status_text.empty()
        
        # Rank signals
        ranked = rank(all_sigs)
        
        # Apply filters
        if watch_direction_filter == "LONG only":
            ranked = [s for s in ranked if s.direction == "LONG"]
        elif watch_direction_filter == "SHORT only":
            ranked = [s for s in ranked if s.direction == "SHORT"]
        
        # Filter by minimum score
        ranked = [s for s in ranked if s.score >= watch_min_score]
        
        # Limit to top N
        ranked = ranked[:watch_top_n]
        
        if not ranked:
            st.info("ℹ️ No breakout candidates found with current filters.")
            st.stop()
        
        # ═══════════════════════════════════════════════════
        # PODIUM DISPLAY (Top 3)
        # ═══════════════════════════════════════════════════
        st.subheader("🏆 Top 3 Breakout Candidates")
        
        podium_cols = st.columns([1, 1.2, 1])  # Silver, Gold, Bronze proportions
        
        podium_order = [1, 0, 2] if len(ranked) >= 3 else [0, 1, 2][:len(ranked)]
        medals = ["🥈", "🥇", "🥉"]
        colors = ["#C0C0C0", "#FFD700", "#CD7F32"]
        
        for col_idx, rank_idx in enumerate(podium_order):
            if rank_idx < len(ranked):
                sig = ranked[rank_idx]
                with podium_cols[col_idx]:
                    medal = medals[rank_idx]
                    color = colors[rank_idx]
                    
                    st.markdown(f"""
                    <div style="background: {color}; padding: 20px; border-radius: 10px; text-align: center;">
                        <h1 style="margin: 0; color: white;">{medal}</h1>
                        <h2 style="margin: 0; color: white;">{sig.ticker}</h2>
                        <p style="margin: 5px 0; color: white; font-size: 1.2em;">{sig.direction}</p>
                        <p style="margin: 5px 0; color: white;">Score: <b>{sig.score:.2f}</b></p>
                        <p style="margin: 5px 0; color: white;">Break: <b>{sig.breakout_pct*100:.2f}%</b></p>
                        <p style="margin: 5px 0; color: white; font-size: 0.9em;">{sig.tf} • ${sig.entry:.2f}</p>
                    </div>
                    """, unsafe_allow_html=True)
        
        st.divider()
        
        # ═══════════════════════════════════════════════════
        # FULL RANKING TABLE
        # ═══════════════════════════════════════════════════
        st.subheader(f"📊 Complete Ranking (Top {len(ranked)})")
        
        # Create DataFrame
        df_watchlist = pd.DataFrame([
            {
                "Rank": idx + 1,
                "Ticker": s.ticker,
                "Direction": s.direction,
                "TF": s.tf,
                "Score": round(s.score, 2),
                "Break %": round(s.breakout_pct * 100, 2),
                "Entry": round(s.entry, 2),
                "Level": round(s.level, 2),
                "Strength": "🟢" * int(min(s.score, 10) / 2) if s.direction == "LONG" else "🔴" * int(min(s.score, 10) / 2),
                "Volume": "✅" if s.vol_ok else "❌",
                "HTF": "✅" if s.htf_ok else "❌",
            }
            for idx, s in enumerate(ranked)
        ])
        
        # Style the dataframe
        st.dataframe(
            df_watchlist,
            use_container_width=True,
            height=600,
            column_config={
                "Rank": st.column_config.NumberColumn(format="%d"),
                "Score": st.column_config.ProgressColumn(
                    "Score",
                    format="%.2f",
                    min_value=0,
                    max_value=10,
                ),
                "Break %": st.column_config.NumberColumn(format="%.2f%%"),
                "Entry": st.column_config.NumberColumn(format="$%.2f"),
                "Level": st.column_config.NumberColumn(format="$%.2f"),
            }
        )
        
        # Export CSV
        csv = df_watchlist.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download Watchlist (CSV)",
            csv,
            f"watchlist_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
            "text/csv",
            key="download-watchlist"
        )
        
        st.divider()
        
        # ═══════════════════════════════════════════════════
        # STATISTICS OVERVIEW
        # ═══════════════════════════════════════════════════
        st.subheader("📈 Watchlist Statistics")
        
        stat_cols = st.columns(4)
        
        with stat_cols[0]:
            st.metric("Total Candidates", len(ranked))
        
        with stat_cols[1]:
            long_count = len([s for s in ranked if s.direction == "LONG"])
            st.metric("LONG Signals", long_count)
        
        with stat_cols[2]:
            short_count = len([s for s in ranked if s.direction == "SHORT"])
            st.metric("SHORT Signals", short_count)
        
        with stat_cols[3]:
            avg_score = sum(s.score for s in ranked) / len(ranked) if ranked else 0
            st.metric("Avg Score", f"{avg_score:.2f}")

# ═══════════════════════════════════════════════════
# TAB 3: BACKTESTING
# ═══════════════════════════════════════════════════
with tab3:
    st.header("📊 Strategy Backtesting")
    st.markdown("Validate the breakout strategy on historical data")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("⚙️ Backtest Parameters")
        
        bt_ticker = st.text_input("Ticker", "AAPL")
        bt_direction = st.selectbox("Direction", ["LONG", "SHORT"])
        bt_years = st.slider("Historical Period (years)", 1, 5, 2)
        
        st.divider()
        
        bt_lookback = st.slider("Donchian Lookback", 20, 100, 55, 5)
        bt_atr_period = st.slider("ATR Period", 10, 30, 14, 1)
        bt_rr = st.slider("Risk/Reward Target", 1.0, 5.0, 2.0, 0.5)
        bt_stop_mult = st.slider("Stop ATR Multiplier", 0.5, 3.0, 1.0, 0.1)
        bt_max_bars = st.slider("Max Bars Hold", 5, 50, 20, 5)
        
        bt_require_trend = st.checkbox("Require HTF Trend Filter", value=True)
        
        run_backtest_btn = st.button("🚀 Run Backtest", type="primary", use_container_width=True)
    
    with col2:
        if run_backtest_btn:
            with st.spinner(f"Running backtest on {bt_ticker}..."):
                try:
                    # Fetch historical data
                    provider = YFinanceProvider()
                    bundle = provider.fetch(bt_ticker, ["1d"], 0, bt_years)
                    
                    if "1d" not in bundle.frames or len(bundle.frames["1d"]) < 100:
                        st.error("❌ Not enough historical data")
                        st.stop()
                    
                    df_bt = bundle.frames["1d"]
                    
                    # Run backtest
                    result = run_backtest(
                        df=df_bt,
                        direction=bt_direction,
                        lookback=bt_lookback,
                        atr_period=bt_atr_period,
                        rr_target=bt_rr,
                        stop_atr_mult=bt_stop_mult,
                        max_bars_hold=bt_max_bars,
                        require_trend=bt_require_trend
                    )
                    
                    if result is None:
                        st.error("❌ Backtest failed (not enough data or no signals)")
                        st.stop()
                    
                    # Display summary
                    st.subheader("📈 Backtest Results")
                    
                    # Metrics row
                    metric_cols = st.columns(4)
                    
                    with metric_cols[0]:
                        st.metric("Total Trades", result.total_trades)
                    with metric_cols[1]:
                        st.metric("Win Rate", f"{result.winrate:.1f}%")
                    with metric_cols[2]:
                        st.metric("Expectancy", f"{result.expectancy:.3f}R")
                    with metric_cols[3]:
                        profit_color = "normal" if result.profit_factor >= 1.5 else "inverse"
                        st.metric("Profit Factor", f"{result.profit_factor:.2f}")
                    
                    st.divider()
                    
                    # Equity curve
                    st.subheader("📊 Equity Curve")
                    
                    fig_equity = go.Figure()
                    fig_equity.add_trace(go.Scatter(
                        y=result.equity_curve,
                        mode='lines',
                        name='Equity',
                        line=dict(color='green' if result.equity_curve[-1] > 0 else 'red', width=2)
                    ))
                    
                    fig_equity.update_layout(
                        xaxis_title="Trade Number",
                        yaxis_title="Cumulative Return (R)",
                        height=400,
                        hovermode='x unified'
                    )
                    
                    st.plotly_chart(fig_equity, use_container_width=True)
                    
                    # Detailed summary
                    st.subheader("📋 Detailed Statistics")
                    st.text(backtest_summary(result))
                    
                    # Trades table
                    st.subheader("📝 Trade History (last 20)")
                    
                    df_trades = pd.DataFrame([
                        {
                            "Entry Date": t.entry_date,
                            "Exit Date": t.exit_date,
                            "Direction": t.direction,
                            "Entry": round(t.entry_price, 2),
                            "Exit": round(t.exit_price, 2),
                            "Result (R)": round(t.result, 2),
                            "PnL %": round(t.pnl_pct, 2),
                            "Bars Held": t.bars_held,
                            "Exit": t.exit_reason
                        }
                        for t in result.trades[-20:]
                    ])
                    
                    st.dataframe(df_trades, use_container_width=True)
                    
                    # Export trades
                    csv_trades = pd.DataFrame([t.__dict__ for t in result.trades]).to_csv(index=False).encode("utf-8")
                    st.download_button(
                        "⬇️ Download All Trades (CSV)",
                        csv_trades,
                        f"backtest_{bt_ticker}_{datetime.now().strftime('%Y%m%d')}.csv",
                        "text/csv",
                        key="download-backtest"
                    )
                    
                except Exception as e:
                    st.error(f"❌ Backtest error: {str(e)}")
                    import traceback
                    st.code(traceback.format_exc())

# ═══════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════
st.divider()
st.caption(f"🕐 Last update: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} • Powered by yfinance")
