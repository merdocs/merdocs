"""Translate labels only. Never reserialize the SVG, encoded artwork or data."""
import calendar
import re

WORDS = {
    "THIÊN ĐẠO MỆNH THƯ":"THE CELESTIAL SCROLL",
    "Nghịch Thiên Kiếm Tu":"Heaven-Defying Swordsman",
    "Vạn Kiếm Tông":"Order of Ten Thousand Blades",
    "Linh căn    Lôi – Băng      ·      Kiếm tâm    Bất Diệt":"Affinity   Thunder &amp; Ice   ·   Resolve   Unyielding",
    "Bản mệnh    Vấn Đạo Kiếm      ·      Hộ pháp    Thanh Long":"Blade   Wayseeker   ·   Guardian   Azure Dragon",
    "Nhập đạo":"Joined", "Viên mãn":"Final realm", "ĐẠO CƠ":"FOUNDATIONS",
    "Tàng Kinh Các":"The Archive", "Thiên Kiếm Phổ":"Celestial Blades",
    "Xích Viêm Kiếm":"Flame Blade", "Hàn Băng Kiếm":"Ice Blade",
    "Kim Lôi Kiếm":"Thunder Blade","Thanh Xà Kiếm":"Serpent Blade",
    "Cửu Thiên Sơn Hà Đồ":"Map of the Nine Heavens",
    "Tiên đồ sơ khởi — Bí cảnh chưa khai mở.":"The hidden realms are still sealed.",
    "THIÊN CÔNG KHAI VẬT":"THE CELESTIAL FORGE",
    "Thần binh đang được luyện hóa.":"The forge is still at work.",
    "Vạn Cổ Trường Hà":"River of Time","Thiên Cơ Kính":"Observatory",
    "Chưa có kho gốc xác định ngôn ngữ":"No primary language recorded yet",
    "Vấn Đạo Thạch":"Contact","Tinh đồ":"Star chart",
    "365 ngày sáng thế":"365 days of creation","Mỗi ô là một ngày":"One tile per day",
    "Mộng Cảnh Vô Hạn":"Infinite Dream","Thiên Địa Đảo Chuyển":"Inverted Worlds",
    "TUYẾT SƠN CÔ ĐỘC":"SOLITUDE IN THE SNOW",
    "Giữa nhân gian ồn ào,":"Amid the noise of the world,",
    "ta chọn một con đường riêng.":"I choose my own path.",
    "Lấy code làm kiếm, lấy tâm hỏi đạo.":"Code is my blade. Heart is my guide.",
    "Vấn Đạo Kiếm":"Wayseeker","Thiên tượng":"Celestial sky",
    "Kỷ niệm nhập đạo":"Anniversary","Đột phá cảnh giới":"Breakthrough",
    "Kiếm Vũ":"Sword Dance", "KIẾM VŨ":"SWORD DANCE",
    "PHÁ CẢNH":"ASCENSION", "Phá Cảnh":"Ascension",
    "Mưa sao băng":"Meteor shower","Thanh long xuất thế":"Dragon rising",
    "Nhật thực":"Solar eclipse","Huyết nguyệt":"Blood moon",
    "Cổ thần thức tỉnh":"Ancient god awakes","Thiên địa đại kiếp":"Great calamity",
    "Thiên Kiếp Giáng Thế":"Night of Thunder","Bình Minh Khai Đạo":"First Light",
    "Thanh Thiên Kiếm Vũ":"Skyward Blades","Hoàng Hôn Vấn Đạo":"Path at Dusk",
    "Nguyệt Hạ Kiếm Tiên":"Moonlit Sword",
    "Mùa Đông":"Winter","Mùa Xuân":"Spring","Mùa Hạ":"Summer","Mùa Thu":"Autumn",
    "Sương mù":"Mist","Tuyết rơi":"Snow","Thanh thiên":"Clear skies",
    "Gió và linh khí":"Spirit wind","Thiên lôi":"Thunder","Bình minh":"Dawn",
    "Thiên kiếp":"Tribulation", "Kiếm khí":"Blade aura",
    "Linh mạch":"Energy pulse","Nhịp tim lập trình":"Coding pulse",
    "Bạch Hổ":"White Tiger","Huyền Vũ":"Black Tortoise","Chu Tước":"Vermilion Bird",
    "Linh Hồ":"Spirit Fox","Tiên Hạc":"Crane","Thanh Long":"Azure Dragon",
    "Kỳ Lân":"Qilin","Hắc Long":"Black Dragon","Thượng Cổ Thần Long":"Elder Dragon",
    "Phàm Kiếm":"Mortal Blade","Thanh Linh Kiếm":"Spirit Blade",
    "Hàn Nguyệt Kiếm":"Frost Moon","Thiên Lôi Kiếm":"Storm Blade",
    "Tinh Thần Kiếm":"Star Blade","Hư Không Kiếm":"Void Blade",
    "Nghịch Thiên Kiếm":"Defiant Blade","Vấn Đạo Đế Kiếm":"Imperial Blade",
    "Thanh Vân Phong":"Azure Peak","Vạn Kiếm Sơn":"Mount of Swords",
    "Thiên Cơ Các":"Star Pavilion","Tử Lôi Cốc":"Thunder Vale",
    "Hàn Nguyệt Cung":"Moon Palace","Thượng Cổ Bí Cảnh":"Ancient Realm",
    "Vô Tự Thiên Thư":"Silent Scroll","Cửu Chuyển Linh Đỉnh":"Ninefold Cauldron",
    "Trấn Hồn Tháp":"Spirit Tower","Thiên Lôi Ấn":"Thunder Seal","Huyết Nguyệt Kiếm":"Blood Moon",
    "Luyện Khí":"Qi Gathering","Trúc Cơ":"Foundation","Kết Đan":"Golden Core",
    "Nguyên Anh":"Nascent Soul","Hóa Thần":"Soul Form","Anh Biến":"Soul Change",
    "Vấn Đỉnh":"Ascendant","Âm Hư":"Yin Void","Dương Thực":"Yang Form",
    "Khuy Niết":"Nirvana Sight","Tịnh Niết":"Purification","Toái Niết":"Shattering",
    "tu vi":"XP","đóng góp":"contributions","ngày":"days"," sao ":" stars ",
}
WORDS.update({key.upper():value.upper() for key,value in list(WORDS.items()) if '&' not in value})
WORDS.update({"Năm thứ":"Year","ngày từ khi tạo tài khoản":"days since signup","90 ngày gần nhất":"last 90 days","Sương mù":"Mist","Bình minh":"Dawn","Thiên lôi":"Lightning","Thanh thiên":"Clear sky","Tuyết rơi":"Snow","Gió mạnh":"Wind","Nhập đạo":"Joined","TUYẾT SƠN CÔ ĐỘC":"SNOWBOUND","Giữa nhân gian ồn ào,":"In a restless world,","ta chọn một con đường riêng.":"I choose my own path."})
LABEL = re.compile('|'.join(map(re.escape, sorted(WORDS, key=len, reverse=True))))


def english(s):
    def swap(m):
        tag, label=m.groups()
        if re.fullmatch(r'T(?:[1-9]|1[0-2])',label) and 'y="397"' in tag:
            label=calendar.month_abbr[int(label[1:])]
        label=re.sub(r'Còn (\d+) tu vi tới ',r'\1 XP to ',label)
        label=LABEL.sub(lambda hit:WORDS[hit.group()],label)
        label=re.sub(r'\b1 days\b','1 day',label)
        label=re.sub(r'\b1 contributions\b','1 contribution',label)
        if 'monospace' in tag and len(label)>41:
            tag=tag.replace('font-size="25"', 'font-size="22"')
        return tag+label+'</text>'
    return re.sub(r'(<text\b[^>]*>)([^<]*)</text>',swap,s)


def theme(name,s):
    """A pearl and ink paper palette. Heatmap cells and series colors stay intact."""
    if 'id="ascension-paper"' in s:
        return s
    if name not in 'profile cultivation map terminal stars terrain forge skills analytics contributions contact pulse skyline'.split():
        return s
    css = """
    #deep stop:first-child{stop-color:#fffdf5}
    #deep stop:last-child{stop-color:#c8dfef}
    text{fill:#102947}
    text[fill="#D4B978"]{fill:#884429}
    """
    if name in ('skills','contributions'):
        css += 'image{opacity:.16}text{paint-order:stroke;stroke:#eef7fd;stroke-width:2px}'
    if name in ('terminal','contact'):
        css += 'rect[fill="#07111F"],rect[fill="#081321"]{fill:#e6f1f7}'
    if name in ('stars','cultivation','analytics','skills','forge','contact','terminal','pulse'):
        css += 'g[stroke],polyline[stroke],circle[stroke]{stroke:#3f6484}#metal stop:last-child{stop-color:#1c4866}'
    if name=='profile':
        css += 'rect[fill="#edf1f2"]{fill:#fff7e7}text[x="922"]{fill:white}'
    if name=='map':
        css += 'image:first-of-type{opacity:.74}rect[fill="#081321"]{fill:#fff9ed}text{paint-order:stroke;stroke:#fffcf4;stroke-width:2px}'
    if name=='skyline':
        css += '#shade stop{stop-color:#fff8e8}path[fill="#0b213c"]{fill:#7599af}text[y="188"]{paint-order:stroke;stroke:#fff8ea;stroke-width:3px}'
    if name=='pulse':
        css += 'path[stroke]{stroke:#30698b}'
    style='<style id="ascension-paper">@media (prefers-color-scheme: light){'+css+'}</style>'
    return s.replace('</svg>',style+'</svg>',1)
