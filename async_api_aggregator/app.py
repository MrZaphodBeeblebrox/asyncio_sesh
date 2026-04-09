import asyncio
import aiohttp


COUNTRY_URL = "https://restcountries.com/v3.1/name/india?fullText=true"
QUOTE_URL = "https://api.quotable.io/random"
BTC_URL = "https://api.coindesk.com/v1/bpi/currentprice.json"


async def fetch_json(session, url):
    try:
        async with session.get(url, timeout=10) as response:
            response.raise_for_status()
            return await response.json()
    except Exception as e:
        return {"error": str(e)}


async def get_country(session):
    data = await fetch_json(session, COUNTRY_URL)
    if "error" in data:
        return {"country_error": data["error"]}

    country = data[0]
    return {
        "country": country.get("name", {}).get("common"),
        "capital": country.get("capital", ["Unknown"])[0],
        "region": country.get("region"),
    }


async def get_quote(session):
    data = await fetch_json(session, QUOTE_URL)
    if "error" in data:
        return {"quote_error": data["error"]}

    return {
        "quote": data.get("content"),
        "author": data.get("author"),
    }


async def get_btc_price(session):
    data = await fetch_json(session, BTC_URL)
    if "error" in data:
        return {"btc_error": data["error"]}

    return {
        "btc_usd": data.get("bpi", {}).get("USD", {}).get("rate")
    }


async def main():
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(
            get_country(session),
            get_quote(session),
            get_btc_price(session),
        )

    final_data = {}
    for item in results:
        final_data.update(item)

    print("\n=== Async API Aggregator ===")
    print(f"Country : {final_data.get('country', 'N/A')}")
    print(f"Capital : {final_data.get('capital', 'N/A')}")
    print(f"Region  : {final_data.get('region', 'N/A')}")
    print(f"BTC USD : {final_data.get('btc_usd', 'N/A')}")
    print(f'Quote   : "{final_data.get("quote", "N/A")}"')
    print(f"Author  : {final_data.get('author', 'N/A')}")


if __name__ == "__main__":
    asyncio.run(main())
