import random
from flask import Flask, jsonify

app = Flask(__name__)

HO_VIET = [
    "nguyen", "tran", "le", "pham", "huynh", "phan", "vu", "dang", "bui", 
    "do", "ho", "ngo", "duong", "ly", "dinh", "nguy", "trinh", "vo", 
    "dao", "cao", "chau", "diep", "giang", "ha", "lai", "lam", "luong", 
    "mach", "thach", "thoi", "ton", "trung", "chu", "khuong", "tieu", 
    "quach", "hang", "hinh", "hung", "kich", "lang", "lac", "mac", 
    "thanh", "thai", "trieu", "trinh", "quang", "tuy", "vien", "xa", 
    "yen", "can", "co", "cu", "dao", "giao", "khac", "khieu", "kim",
    "lac", "luc", "luu", "manh", "mong", "nhat", "ninh", "quan", "thieu",
    "thoi", "trung", "van", "vi", "y", "ung"
]

TEN_DEM_VIET = [
    "van", "thi", "minh", "quang", "hoang", "duc", "thanh", "hai", "xuan", 
    "ngoc", "kim", "hong", "anh", "gia", "phu", "huy", "bao", "tien", 
    "y", "cam", "tra", "my", "kieu", "phuc", "khanh", "quoc", "tan", 
    "hien", "trang", "nhu", "thao", "tuan", "vinh", "viet", "dang", 
    "tien", "quyet", "dat", "duy", "nhut", "vi", "nhat", "an", "bang", 
    "chien", "chinh", "cong", "dieu", "giang", "ha", "hoa", "hoan", 
    "huong", "khanh", "lan", "linh", "loi", "long", "mai", "manh", 
    "nam", "nghi", "ngoc", "nhan", "phat", "quynh", "sang", "sy", 
    "thien", "thuy", "thuong", "trung", "uy", "vu", "binh", "dai", 
    "diem", "huong", "kieu", "phong", "sam", "son", "tai", "toan",
    "tung", "uyen", "xinh", "y"
]

TEN_VIET = [
    "anh", "viet", "dung", "hieu", "son", "phuong", "tram", "linh", "kien", 
    "huy", "bao", "khoa", "tu", "binh", "cat", "dai", "giang", "thang", 
    "long", "nghia", "nhan", "phat", "quyen", "tai", "thien", "vui", 
    "yen", "ha", "oanh", "nham", "thuy", "thu", "toan", "sam", "duy", 
    "thinh", "nga", "y", "lam", "chanh", "khang", "manh", "quynh",
    "an", "ba", "canh", "chinh", "cong", "dat", "hien", "hoai", "khoi",
    "loc", "luan", "ngoc", "phong", "sang", "son", "tam", "thai", "thuan",
    "trung", "tue", "uyen", "vinh", "xuan", "ai", "bich", "chau", "cuc", 
    "diep", "diem", "huong", "lan", "lien", "mai", "mien", "mieu", "nhung", 
    "phuc", "quy", "sen", "suong", "trang", "truc", "tuyet", "van", "vy", 
    "vuong", "cuong", "quan", "quoc", "tan", "tung", "minh", "quyet", 
    "truong", "vu", "hiep", "hung", "khanh", "lap", "nam", "nghi", 
    "nguyen", "phuong", "sy", "binh", "hoan", "khuong", "lien", "lieu", 
    "luong", "nghiem", "nhu", "suong", "thanh", "thai", "thien", "thuy", 
    "tinh", "toan", "trinh", "tuan", "van", "yen", "xinh", "cat", "giao",
    "lam", "long", "manh", "suong", "tuyet", "y", "vy", "thang", "dat"
]

def generate_random_username():
    ho = random.choice(HO_VIET)
    
    ten_dem = random.choice(TEN_DEM_VIET) if random.random() > 0.2 else ""
    
    ten = random.choice(TEN_VIET)
    
    full_name_no_space = ho + ten_dem + ten
    
    intermediate_number = str(random.randint(100, 999999))
    
    final_number = str(random.randint(10, 99999))
    
    username = f"{full_name_no_space}{intermediate_number}.{final_number}"
    
    return username

@app.route('/api/random-username', methods=['GET'])
def get_random_username():
    random_name = generate_random_username()
    
    return jsonify({
        "username": random_name,
        "format": "<hotenkhongdaukhongcach><sotrunggian>.<soketthuc>"
    })

if __name__ == '__main__':
    app.run(debug=True)
