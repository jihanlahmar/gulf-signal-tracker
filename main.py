"""🇲🇦→🇸🇦 Gulf Signal Tracker | Morocco-Gulf Investment Risk Analytics"""
from dotenv import load_dotenv
import yfinance as yf, requests, pandas as pd, os
from datetime import datetime
from pathlib import Path
from modules.sentiment_engine import SentimentEngine, ASSET_KEYWORDS

load_dotenv()

class GulfSignalTracker:
    def __init__(self):
        self.output_dir = Path("output"); self.output_dir.mkdir(exist_ok=True)
        self.exchangerate_key = os.getenv('EXCHANGE_RATE_API_KEY')
        self.sentiment = SentimentEngine()
    
    def get_gulf_stock_price(self, ticker):
        try:
            stock = yf.Ticker(ticker); hist = stock.history(period="7d")
            if hist.empty: return None, None
            cur, old = hist['Close'].iloc[-1], hist['Close'].iloc[0]
            chg = ((cur - old) / old) * 100
            return round(cur,2), round(chg,2)
        except: return None, None
    
    def get_fx_rate(self, base, quote):
        try:
            url = f"https://v6.exchangerate-api.com/v6/{self.exchangerate_key}/pair/{base}/{quote}"
            r = requests.get(url, timeout=5); d = r.json()
            if d['result']=='success': return round(d['conversion_rate'],4)
            return None
        except: return None
    
    def generate_signal(self, price_chg, sentiment):
        if price_chg is None: return "NEUTRAL", "No price data"
        if price_chg>1.0 and sentiment=="Positive": return "BULLISH", f"Price +{price_chg}%, positive news"
        if price_chg<-1.0 and sentiment=="Negative": return "BEARISH", f"Price {price_chg}%, negative news"
        return "NEUTRAL", f"Low volatility or mixed signals"
    
    def run(self):
        print(f"\n🇲🇦→🇸🇦 Gulf Signal Tracker | {datetime.now().strftime('%Y-%m-%d')}\n")
        signals = []
        
        # TAQA (Price + Sentiment)
        p,c = self.get_gulf_stock_price('TAQA.AD')
        sent, score, count = self.sentiment.get_asset_sentiment('TAQA', ASSET_KEYWORDS['TAQA'])
        if p: signals.append({'Asset':'TAQA (ADX)','Price':p,'7D_Change_pct':c,'Sentiment':sent,'Signal':self.generate_signal(c,sent)[0],'Reason':self.generate_signal(c,sent)[1]})
        
        # MAD/AED (FX + Sentiment)
        r = self.get_fx_rate('MAD','AED')
        sent, score, count = self.sentiment.get_asset_sentiment('FX', ['Morocco UAE trade', 'MAD AED forex'])
        if r: signals.append({'Asset':'MAD/AED','Price':r,'7D_Change_pct':0.0,'Sentiment':sent,'Signal':self.generate_signal(0.0,sent)[0],'Reason':self.generate_signal(0.0,sent)[1]})
        
        # OCP (Sentiment-only for now)
        sent, score, count = self.sentiment.get_asset_sentiment('OCP', ASSET_KEYWORDS['OCP'])
        signals.append({'Asset':'OCP Phosphate','Price':'—','7D_Change_pct':'—','Sentiment':sent,'Signal':'BULLISH' if sent=='Positive' else 'BEARISH' if sent=='Negative' else 'NEUTRAL','Reason':f"{count} headlines analyzed"})
        
        # Tanger Med (Sentiment-only)
        sent, score, count = self.sentiment.get_asset_sentiment('Tanger Med', ASSET_KEYWORDS['Tanger Med'])
        signals.append({'Asset':'Tanger Med','Price':'—','7D_Change_pct':'—','Sentiment':sent,'Signal':'BULLISH' if sent=='Positive' else 'BEARISH' if sent=='Negative' else 'NEUTRAL','Reason':f"{count} headlines analyzed"})
        
        if signals:
            df = pd.DataFrame(signals)
            print(df[['Asset','Price','7D_Change_pct','Sentiment','Signal','Reason']].to_string(index=False))
            df.to_csv(self.output_dir/f"signals_{datetime.now().strftime('%Y-%m-%d')}.csv", index=False)
            print(f"\n💾 Saved to output/")
        return signals

if __name__=="__main__": GulfSignalTracker().run()
