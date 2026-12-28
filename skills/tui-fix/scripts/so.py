#!/usr/bin/env python3
"""so.py — kiem tra va tinh toan tren so bug cua tui-fix.

Dung: python3 so.py <lenh> [duong-dan] [--tran <n>]
  init      tao so rong
  validate  kiem tinh nhat quan (loi cung + canh bao)
  queue     xep hang + gom lo song song + danh sach cho
  debt      danh sach no tin hieu
  stats     bang trang thai

Mac dinh duong dan: .tui-fix/so.json
--tran <n>  doi tran cung cua validate (mac dinh 10)
"""
import json
import sys
from pathlib import Path

MAC_DINH = ".tui-fix/so.json"
TRAN_CUNG = 10

TANG = ["S0", "S1", "S2", "S3", "S4"]
TIN_HIEU = ["T0", "T1", "T2", "T3", "T4"]

# trang thai -> dieu kien bat buoc
TRANG_THAI = {
    "moi": set(),
    "khong_tai_hien": set(),
    "khong_phai_bug": set(),
    "da_tai_hien": {"tai_hien_on_dinh"},
    "da_gom": {"tai_hien_on_dinh", "co_cum"},
    "co_gia_thuyet": {"tai_hien_on_dinh", "co_cum", "co_gia_thuyet"},
    "chan": {"tai_hien_on_dinh", "co_gia_thuyet"},
    "dang_sua": {"tai_hien_on_dinh", "co_cum", "co_gia_thuyet", "tran_dat"},
    "dung_tran": {"tai_hien_on_dinh", "co_gia_thuyet"},
    "cho_doi_chung": {"tai_hien_on_dinh", "co_gia_thuyet", "co_lich_su"},
    "xong": {"doi_chung_dat"},
    "chet_theo": {"co_cum"},
}

# trang thai duoc tinh la "con phai lam"
CON_LAM = {"moi", "da_tai_hien", "da_gom", "co_gia_thuyet", "dang_sua",
           "cho_doi_chung", "chan", "dung_tran", "khong_tai_hien"}


def doc(path):
    p = Path(path)
    if not p.exists():
        sys.exit(f"Khong thay so bug: {path}\nChay: python3 so.py init {path}")
    return json.loads(p.read_text(encoding="utf-8"))


def chi_so(bang, gia_tri, mac_dinh=-1):
    return bang.index(gia_tri) if gia_tri in bang else mac_dinh


def tin_hieu_cua(bug, so):
    """Tin hieu cua rieng bug, khong co thi lay muc chung cua du an."""
    rieng = (bug.get("tai_hien") or {}).get("tin_hieu")
    return rieng or so.get("tin_hieu_cao_nhat") or "T0"


# ---------------------------------------------------------------- validate

def validate(so, tran=TRAN_CUNG):
    loi, canh = [], []
    bugs = so.get("bug", [])
    cums = so.get("cum", [])
    bug_theo_id = {b.get("id"): b for b in bugs}
    cum_theo_id = {c.get("id"): c for c in cums}

    if len(bug_theo_id) != len(bugs):
        loi.append("Co id bug trung nhau")
    if len(cum_theo_id) != len(cums):
        loi.append("Co id cum trung nhau")

    for b in bugs:
        bid = b.get("id", "?")
        tt = b.get("trang_thai")
        if tt not in TRANG_THAI:
            loi.append(f"{bid}: trang_thai khong hop le: {tt}")
            continue

        dk = TRANG_THAI[tt]
        tai_hien = b.get("tai_hien") or {}
        lich_su = b.get("lich_su") or []

        if "tai_hien_on_dinh" in dk and not tai_hien.get("on_dinh"):
            loi.append(f"{bid}: trang_thai '{tt}' nhung tai_hien.on_dinh khong bat "
                       f"(NTBB 4: khong tai hien on dinh thi khong sua)")
        if "co_cum" in dk and not b.get("cum"):
            loi.append(f"{bid}: trang_thai '{tt}' nhung chua thuoc cum nao")
        if "co_gia_thuyet" in dk and not b.get("gia_thuyet"):
            loi.append(f"{bid}: trang_thai '{tt}' nhung thieu gia_thuyet "
                       f"(NTBB 2: khong co gia thuyet thi khong cham code)")
        if "co_lich_su" in dk and not lich_su:
            loi.append(f"{bid}: trang_thai '{tt}' nhung lich_su rong")
        if "doi_chung_dat" in dk:
            dc = b.get("doi_chung") or {}
            if not dc.get("bug_quay_lai"):
                loi.append(f"{bid}: danh dau 'xong' nhung doi_chung chua xac nhan "
                           f"bug quay lai khi revert (NTBB 6)")

        # luat tran: tang du dinh <= tran mo boi tin hieu
        td = b.get("tang_du_dinh")
        if td:
            if td not in TANG:
                loi.append(f"{bid}: tang_du_dinh khong hop le: {td}")
            else:
                th = tin_hieu_cua(b, so)
                if chi_so(TANG, td) > chi_so(TIN_HIEU, th):
                    muc = f"tin hieu {th} chi mo toi {TANG[chi_so(TIN_HIEU, th)]}"
                    if tt in ("dang_sua", "cho_doi_chung", "xong"):
                        loi.append(f"{bid}: sua o {td} nhung {muc} (NTBB 3)")
                    elif tt != "chan":
                        canh.append(f"{bid}: can {td} nhung {muc} "
                                    f"-> nen chuyen trang_thai sang 'chan'")

        # tran cung + ly do leo
        if len(lich_su) > tran:
            loi.append(f"{bid}: {len(lich_su)} lan thu, vuot tran cung {tran}")
        dem_tang = {}
        for i, h in enumerate(lich_su):
            t = h.get("tang")
            dem_tang[t] = dem_tang.get(t, 0) + 1
            if dem_tang[t] > 2:
                loi.append(f"{bid}: da thu {dem_tang[t]} lan o tang {t}, "
                           f"toi da 2 lan moi tang")
            if i + 1 < len(lich_su):
                sau = lich_su[i + 1].get("tang")
                if chi_so(TANG, sau) > chi_so(TANG, t):
                    if not h.get("ly_do_leo"):
                        loi.append(f"{bid}: leo {t} -> {sau} ma thieu ly_do_leo")
                    if chi_so(TANG, sau) - chi_so(TANG, t) > 1:
                        loi.append(f"{bid}: nhay {t} -> {sau}, chi duoc leo tung bac")

        # cum
        if b.get("cum"):
            c = cum_theo_id.get(b["cum"])
            if not c:
                loi.append(f"{bid}: tro toi cum khong ton tai: {b['cum']}")
            elif bid not in c.get("thanh_vien", []):
                loi.append(f"{bid}: khong nam trong thanh_vien cua {c['id']}")

    for c in cums:
        cid = c.get("id", "?")
        tv = c.get("thanh_vien", [])
        dd = c.get("dai_dien")
        for m in tv:
            if m not in bug_theo_id:
                loi.append(f"{cid}: thanh vien khong ton tai: {m}")
        if dd not in tv:
            loi.append(f"{cid}: dai_dien '{dd}' khong nam trong thanh_vien")
        elif bug_theo_id[dd].get("vai") != "dai_dien":
            loi.append(f"{cid}: {dd} la dai_dien nhung vai khong phai 'dai_dien'")
        for m in tv:
            if m != dd and bug_theo_id.get(m, {}).get("vai") == "dai_dien":
                loi.append(f"{cid}: {m} co vai 'dai_dien' nhung khong phai dai dien cum")
        if len(tv) == 1:
            canh.append(f"{cid}: cum chi co 1 thanh vien — co chac day la cum?")
        # dai dien nen la thanh vien co tin hieu cao nhat
        if dd in bug_theo_id:
            cao = max(tv, key=lambda m: chi_so(TIN_HIEU, tin_hieu_cua(bug_theo_id[m], so)))
            if cao != dd and chi_so(TIN_HIEU, tin_hieu_cua(bug_theo_id[cao], so)) > \
               chi_so(TIN_HIEU, tin_hieu_cua(bug_theo_id[dd], so)):
                canh.append(f"{cid}: {cao} co tin hieu cao hon dai dien {dd} "
                            f"— can nhac doi dai dien")

    n_kth = sum(1 for b in bugs if b.get("trang_thai") == "khong_tai_hien")
    if n_kth >= 3:
        canh.append(f"{n_kth} bug khong tai hien on dinh — dau hieu thieu quy trinh "
                    f"tai hien (T3), xem lenh 'debt'")
    return loi, canh


# ------------------------------------------------------------------- queue

def xep_hang(so):
    bugs = so.get("bug", [])
    cums = {c["id"]: c for c in so.get("cum", [])}
    co_san = []
    cho_dai_dien = []
    for b in bugs:
        tt = b.get("trang_thai")
        if tt not in CON_LAM or tt in ("chan", "khong_tai_hien", "dung_tran"):
            continue
        if b.get("vai") == "thanh_vien":
            cho_dai_dien.append(b)
            continue
        co_san.append(b)

    def khoa(b):
        cum = cums.get(b.get("cum") or "", {})
        co_cum = len(cum.get("thanh_vien", [])) if cum else 1
        hang = 0 if b.get("chan_hang") else (1 if co_cum > 1 else 2)
        return (hang, -co_cum, b.get("id", ""))

    co_san.sort(key=khoa)
    return co_san, cho_dai_dien


def gom_lo(hang):
    """Cac bug khong giao nhau o cham_file thi lam song song duoc.

    cham_file rong = chua biet cham gi = giao voi tat ca, nen dung lo rieng.
    """
    lo, con = [], list(hang)
    while con:
        if not con[0].get("cham_file"):
            lo.append([con.pop(0)])
            continue
        batch, da_dung, giu = [], set(), []
        for b in con:
            f = set(b.get("cham_file") or [])
            if not f or (f & da_dung):
                giu.append(b)
            else:
                batch.append(b)
                da_dung |= f
        lo.append(batch)
        con = giu
    return lo


# -------------------------------------------------------------------- debt

def no_tin_hieu(so):
    bugs = so.get("bug", [])
    nhom = {}
    for b in bugs:
        tt = b.get("trang_thai")
        if tt not in ("chan", "khong_tai_hien"):
            continue
        hien = tin_hieu_cua(b, so)
        if tt == "khong_tai_hien":
            can = "T3"
        else:
            can = TIN_HIEU[chi_so(TANG, b.get("tang_du_dinh") or "S1")]
        khoa = (b.get("cum") or "-", hien, can)
        nhom.setdefault(khoa, []).append(b["id"])
    return sorted(nhom.items(), key=lambda kv: -len(kv[1]))


# ------------------------------------------------------------------ output

def in_validate(so, tran=TRAN_CUNG):
    loi, canh = validate(so, tran)
    for l in loi:
        print(f"LOI    {l}")
    for c in canh:
        print(f"CANH   {c}")
    if not loi and not canh:
        print("So bug nhat quan.")
    print(f"\n{len(loi)} loi cung, {len(canh)} canh bao")
    return 1 if loi else 0


def in_queue(so):
    hang, cho = xep_hang(so)
    cums = {c["id"]: c for c in so.get("cum", [])}
    if not hang:
        print("Hang doi rong.")
    for i, batch in enumerate(gom_lo(hang), 1):
        song_song = " (lam song song duoc)" if len(batch) > 1 else ""
        print(f"\nLO {i}{song_song}")
        for b in batch:
            c = cums.get(b.get("cum") or "", {})
            co = len(c.get("thanh_vien", [])) if c else 1
            nhan = "CHAN HANG " if b.get("chan_hang") else ""
            them = f"  cum {c['id']} x{co}" if co > 1 else ""
            print(f"  {nhan}{b['id']}  [{b.get('trang_thai')}]  "
                  f"{b.get('trieu_chung','')[:56]}{them}")
    if cho:
        print(f"\nCHO DAI DIEN ({len(cho)}) — khong sua rieng, doi 'chot' cua dai dien")
        for b in cho:
            print(f"  {b['id']}  {b.get('trieu_chung','')[:60]}")
    return 0


def in_debt(so):
    nhom = no_tin_hieu(so)
    if not nhom:
        print("Khong co no tin hieu.")
        return 0
    tong = sum(len(v) for _, v in nhom)
    print(f"NO TIN HIEU — dung {len(nhom)} thu de mo khoa {tong} bug\n")
    for i, ((cum, hien, can), ids) in enumerate(nhom, 1):
        print(f"  N-{i}  {hien} -> {can}   cum {cum}")
        print(f"       mo khoa {len(ids)} bug: {', '.join(ids)}")
    return 0


def in_stats(so):
    bugs = so.get("bug", [])
    dem = {}
    for b in bugs:
        dem[b.get("trang_thai")] = dem.get(b.get("trang_thai"), 0) + 1
    print(f"Tin hieu cao nhat cua du an: {so.get('tin_hieu_cao_nhat','?')}")
    print(f"Tong {len(bugs)} bug, {len(so.get('cum', []))} cum\n")
    for tt in TRANG_THAI:
        if dem.get(tt):
            print(f"  {tt:18} {dem[tt]}")
    con = sum(v for k, v in dem.items() if k in CON_LAM)
    print(f"\n  con phai lam:     {con}")
    return 0


def init(path):
    p = Path(path)
    if p.exists():
        sys.exit(f"Da ton tai: {path}")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({
        "phien_ban": 1, "du_an": "", "tin_hieu_cao_nhat": "T1",
        "bug": [], "cum": []
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Da tao {path}")
    return 0


def tach_tran(args):
    """Tach co --tran <n> khoi tham so, tra ve (tham so con lai, tran)."""
    if "--tran" not in args:
        return args, TRAN_CUNG
    i = args.index("--tran")
    gia_tri = args[i + 1] if i + 1 < len(args) else ""
    if not gia_tri.isdecimal() or int(gia_tri) < 1:
        sys.exit("--tran can mot so nguyen duong, vi du: --tran 5")
    return args[:i] + args[i + 2:], int(gia_tri)


def main():
    args, tran = tach_tran(sys.argv[1:])
    if not args:
        sys.exit(__doc__)
    lenh = args[0]
    path = args[1] if len(args) > 1 else MAC_DINH
    if lenh == "init":
        return init(path)
    so = doc(path)
    return {"validate": lambda s: in_validate(s, tran), "queue": in_queue,
            "debt": in_debt, "stats": in_stats}.get(lenh, lambda _: sys.exit(__doc__))(so)


if __name__ == "__main__":
    try:
        ma = main()
    except BrokenPipeError:
        # bi cat ong (vd: | head) — khong phai loi
        try:
            sys.stdout.close()
        except Exception:
            pass
        ma = 0
    sys.exit(ma)
