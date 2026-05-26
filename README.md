# Ready APIs MCP Server

<!-- mcp-name: com.readyapis/api -->

MCP tools for geo, email, phone, company, DNS, FX, equities, weather, tax, economics, and intelligence — streamable HTTP, one API key.

Get a free key at [readyapis.com/register](https://readyapis.com/register) — no card required.

## Setup

Add to your MCP client config:

```json
{
  "mcpServers": {
    "readyapis": {
      "type": "http",
      "url": "https://readyapis.com/mcp",
      "headers": { "Authorization": "Bearer YOUR_API_KEY" }
    }
  }
}
```

## Transport

Streamable HTTP at `https://readyapis.com/mcp` — works with Claude, Cursor, VS Code, and any MCP-compatible client.

## Tool Categories

- **Geo**: ZIP lookup, IP geolocation, city/county search, nearby search
- **Email**: validation, deliverability, MX/DMARC/SPF checks
- **Phone**: validation, carrier, line type, risk
- **Company**: domain lookup, search, industry, nonprofit
- **DNS**: A/MX/TXT/NS record lookups, WHOIS, reputation
- **FX**: live exchange rates, historical rates, conversion
- **Equities**: stock quotes, financials, ratios, SEC filings
- **Weather**: current conditions, forecast, alerts, air quality
- **Tax**: federal/state brackets, deductions, mileage rates, VAT
- **Economics**: GDP, CPI, unemployment, Fed rates, FRED series
- **Intelligence**: hiring signals, cyber risk, tech stack, company 360

## Resources

- Homepage: [readyapis.com](https://readyapis.com)
- MCP setup page: [readyapis.com/mcp/connect](https://readyapis.com/mcp/connect)
- Docs: [readyapis.com/developers](https://readyapis.com/developers)
- Register: [readyapis.com/register](https://readyapis.com/register)
