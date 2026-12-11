"""Our own plain-shield crests (Cup Run style): club -> [short code, main colour, second colour].
Kit colours only, never a club's badge. Clubs Cup Run already has come from crests_known.json so both games match."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
CRESTS = json.load(open(D + '/crests_known.json'))
CRESTS.update({
 '1. FC Kaiserslautern': ['FCK', '#C8102E', '#FFFFFF'], '1. FC Köln': ['KOE', '#FFFFFF', '#E30613'], '1860 Munich': ['TSV', '#6CACE4', '#FFFFFF'],
 'AC Milan': ['MIL', '#C8102E', '#000000'], 'Al-Arabi': ['ARB', '#C8102E', '#FFFFFF'], 'Al-Gharafa': ['GHA', '#FFD100', '#0033A0'],
 'América': ['AME', '#FFD100', '#002D72'], 'Antalyaspor': ['ANT', '#E30613', '#FFFFFF'], 'Aston Villa': ['AVL', '#670E36', '#95BFE5'],
 'Atlético Madrid': ['ATM', '#CB3524', '#FFFFFF'], 'Auxerre': ['AJA', '#FFFFFF', '#0055A4'], 'Baniyas': ['BNY', '#FFFFFF', '#000000'],
 'Barcelona': ['BAR', '#A50044', '#004D98'], 'Barnet': ['BAR', '#F7A800', '#000000'], 'Bayer Leverkusen': ['B04', '#E32221', '#000000'],
 'Bayern Munich': ['FCB', '#DC052D', '#FFFFFF'], 'Benfica': ['SLB', '#E30613', '#FFFFFF'], 'Blacktown City': ['BLA', '#E30613', '#000000'],
 'Boca Juniors': ['BOC', '#003F87', '#FFD100'], 'Bologna': ['BOL', '#A21C26', '#1A2F48'], 'Bolton Wanderers': ['BOL', '#FFFFFF', '#263C7E'],
 'Borussia Neunkirchen': ['BNK', '#000000', '#FFFFFF'], 'Botafogo': ['BOT', '#000000', '#FFFFFF'], 'Brescia': ['BRE', '#0055A4', '#FFFFFF'],
 'Brøndby': ['BIF', '#FFD100', '#003F87'], 'Cagliari': ['CAG', '#A6192E', '#002B5C'], 'Cannes': ['CAN', '#E30613', '#FFFFFF'],
 'Chemnitzer FC': ['CFC', '#6CACE4', '#FFFFFF'], 'Cobresal': ['COB', '#F26722', '#FFFFFF'], 'Colo-Colo': ['COL', '#FFFFFF', '#000000'],
 'Corinthians': ['COR', '#FFFFFF', '#000000'], 'Crystal Palace': ['CRY', '#1B458F', '#C4122E'], 'Dinamo Zagreb': ['DIN', '#0033A0', '#FFFFFF'],
 'Durgapur Vox Champions': ['DVC', '#0055A4', '#FFD100'], 'Dynamo Kyiv': ['DYN', '#FFFFFF', '#0057B8'], 'Eibar': ['EIB', '#0033A0', '#A50044'],
 'Eintracht Frankfurt': ['SGE', '#000000', '#E1000F'], 'Estudiantes': ['EST', '#FFFFFF', '#E30613'], 'FC Constanța': ['CON', '#0055A4', '#FFFFFF'],
 'Fafe': ['FAF', '#E30613', '#FFFFFF'], 'Galatasaray': ['GAL', '#A90432', '#FDB912'], 'Genoa': ['GEN', '#A6192E', '#002B5C'],
 'Gladsaxe-Hero': ['GLA', '#FFFFFF', '#0033A0'], 'Groningen': ['GRO', '#006A44', '#FFFFFF'], 'Górnik Zabrze': ['GOR', '#0033A0', '#E30613'],
 'Haarlem': ['HFC', '#E30613', '#FFFFFF'], 'Hamburger SV': ['HSV', '#FFFFFF', '#0A3D91'], 'Hebei China Fortune': ['HEB', '#C8102E', '#FFD100'],
 'Hvidovre': ['HIF', '#E30613', '#0033A0'], 'Hércules': ['HER', '#0055A4', '#FFFFFF'], 'Inter': ['INT', '#0068A8', '#000000'],
 'Juventus': ['JUV', '#000000', '#FFFFFF'], 'KB': ['KB', '#FFFFFF', '#000000'], 'LA Galaxy': ['LAG', '#00245D', '#FFD200'],
 'Lazio': ['LAZ', '#87D8F7', '#FFFFFF'], 'Leeds United': ['LEE', '#FFFFFF', '#1D428A'], 'Lille': ['LIL', '#E01E13', '#20325F'],
 'Marseille': ['OM', '#FFFFFF', '#2FAEE0'], 'Monaco': ['ASM', '#E30613', '#FFFFFF'], 'Málaga': ['MAL', '#0055A4', '#FFFFFF'],
 'Nagoya Grampus': ['NAG', '#E30613', '#F7A800'], 'Nantes': ['FCN', '#FFE500', '#007A33'], "Newell's Old Boys": ['NOB', '#E30613', '#000000'],
 'Nîmes': ['NIM', '#E30613', '#FFFFFF'], 'Olympiacos': ['OLY', '#E30613', '#FFFFFF'], 'Orange County Blue Star': ['OCB', '#0033A0', '#FFFFFF'],
 'Osijek': ['OSI', '#0033A0', '#FFFFFF'], 'PSV': ['PSV', '#ED1C24', '#FFFFFF'], 'Paris Saint-Germain': ['PSG', '#004170', '#DA291C'],
 'Parma': ['PAR', '#FFE500', '#0033A0'], 'Platense': ['PLA', '#FFFFFF', '#5C3A21'], 'Pune City': ['PUN', '#F26722', '#4B2A84'],
 'Qatar SC': ['QSC', '#FFD100', '#4B2A84'], 'RC Paris': ['RCP', '#6CACE4', '#FFFFFF'], 'Real Madrid': ['RMA', '#FFFFFF', '#FEBE10'],
 'Real Sociedad': ['RSO', '#0067B1', '#FFFFFF'], 'River Plate': ['RIV', '#FFFFFF', '#E30613'], 'Roma': ['ROM', '#8E1F2F', '#F0BC42'],
 'Sagan Tosu': ['SAG', '#6CACE4', '#E4007F'], 'Sampdoria': ['SAM', '#1B5CB5', '#FFFFFF'], 'Scunthorpe United': ['SCU', '#7A263A', '#9DC3E6'],
 'Sevilla': ['SEV', '#FFFFFF', '#D71920'], 'Sporting CP': ['SCP', '#008057', '#FFFFFF'], 'Sportul Studențesc': ['SPO', '#000000', '#FFFFFF'],
 'St. Gallen': ['FCS', '#008D36', '#FFFFFF'], 'Steaua București': ['STE', '#E30613', '#0033A0'], 'Stuttgarter Kickers': ['SVK', '#0033A0', '#FFFFFF'],
 'Torino': ['TOR', '#8A1E03', '#FFFFFF'], 'Valencia': ['VAL', '#FFFFFF', '#000000'], 'Verona': ['VER', '#0033A0', '#FFE500'],
 'VfB Stuttgart': ['VFB', '#FFFFFF', '#E32219'], 'Vicenza': ['VIC', '#E30613', '#FFFFFF'], 'Vissel Kobe': ['VIS', '#8E1F2F', '#000000'],
 'Wanderers': ['WAN', '#000000', '#FFFFFF'], 'Celta Vigo': ['CEL', '#8AC3EE', '#FFFFFF'],
})
