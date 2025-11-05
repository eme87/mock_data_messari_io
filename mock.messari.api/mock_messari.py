from flask import Flask, jsonify, request

# --- FAKE DATABASE ---
DB = {
    "btc": {
        "id": "1e31218a-e44e-4285-820c-8282ee222035",
        "symbol": "BTC",
        "name": "Bitcoin",
        "slug": "bitcoin",
        "metrics": {
            "market_data": {
                "price_usd": 101234.56
            }
        },
        "profile": {
            "general": {
                "overview": {
                    "tagline": "A peer-to-peer electronic cash system"
                }
            }
        }
    },
    "eth": {
        "id": "21c795f5-1bfd-40c3-858e-e9d7e820c6d0",
        "symbol": "ETH",
        "name": "Ethereum",
        "slug": "ethereum",
        "metrics": {
            "market_data": {
                "price_usd": 3270.44
            }
        },
        "profile": {
            "general": {
                "overview": {
                    "tagline": "A decentralized computing platform"
                }
            }
        }
    },
    "usdt": {
        "id": "51f8ea5e-f426-4f40-939a-db7e05495374",
        "symbol": "USDT",
        "name": "Tether",
        "slug": "tether",
        "metrics": {
            "market_data": {
                "price_usd": 1.00
            }
        },
        "profile": {
            "general": {
                "overview": {
                    "tagline": "Cryptocurrency backed by U.S. dollars"
                }
            }
        }
    },
    "link": {
        "id": "a9c04b71-33e4-4fed-8126-cf1612c7e198",
        "symbol": "LINK",
        "name": "Chainlink",
        "slug": "chainlink",
        "metrics": {
            "market_data": {
                "price_usd": 14.25
            }
        },
        "profile": {
            "general": {
                "overview": {
                    "tagline": "Decentralized oracle network"
                }
            }
        }
    }
}
# ---------------------

app = Flask(__name__)

# Mock for: CryptoCurrencyService
@app.route('/api/v2/assets', methods=['GET'])
def get_v2_assets():
    return jsonify({
        "status": {"timestamp": "2025-11-05T20:00:00Z"},
        "data": list(DB.values()) 
    })

# --- Mock for: SHOPPINGCARTSERVICE ---
@app.route('/api/v1/assets/<asset_key>/metrics/market-data', methods=['GET'])
def get_v1_asset_metrics(asset_key):
    asset = DB.get(asset_key.lower()) 
    if not asset:
        return jsonify({"status": {"error_code": 404, "error_message": "Not Found"}}), 404
        
    # Return the data in the specific nested format this endpoint expects
    return jsonify({
        "status": {"timestamp": "2025-11-05T20:00:00Z"},
        "data": {
            "market_data": asset["metrics"]["market_data"]
        }
    })

# ---------------------------------------------------

# Mock for: ExchangeService
@app.route('/api/v1/markets', methods=['GET'])
def get_v1_markets():
    fake_exchanges = [
        {"id": "1", "name": "Fake-Coinbase", "slug": "fake-coinbase", "price_usd": 123.45},
        {"id": "2", "name": "Mock-Binance", "slug": "mock-binance", "price_usd": 543.21}
    ]
    return jsonify({
        "status": {"timestamp": "2025-11-05T20:00:00Z"},
        "data": fake_exchanges
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)