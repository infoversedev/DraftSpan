import re
from typing import List, Tuple

class DraftSpan:
    """Utility for managing and extracting spans from a draft document."""
    def __init__(self, text: str):
        self.text = text
        self.spans: List[Tuple[int, int]] = []  # (start, end)

    def add_span(self, start: int, end: int) -> None:
        """Add a span by character indices, normalizing order."""
        if start > end:
            start, end = end, start
        start = max(0, start)
        end = min(len(self.text), end)
        self.spans.append((start, end))

    def add_regex(self, pattern: str, flags: int = 0) -> None:
        """Add spans for all regex matches."""
        for m in re.finditer(pattern, self.text, flags):
            self.spans.append((m.start(), m.end()))

    def _merge_spans(self) -> List[Tuple[int, int]]:
        """Merge overlapping or adjacent spans."""
        if not self.spans:
            return []
        sorted_spans = sorted(self.spans, key=lambda s: s[0])
        merged = [sorted_spans[0]]
        for cur_start, cur_end in sorted_spans[1:]:
            last_start, last_end = merged[-1]
            if cur_start <= last_end:
                merged[-1] = (last_start, max(last_end, cur_end))
            else:
                merged.append((cur_start, cur_end))
        return merged

    def extract(self, preserve_order: bool = True) -> str:
        """Concatenate text of merged spans."""
        merged = self._merge_spans()
        parts = [self.text[s:e] for s, e in merged]
        return " ".join(parts if preserve_order else list(reversed(parts)))

    def clear(self) -> None:
        """Clear all stored spans."""
        self.spans.clear()

    def __repr__(self) -> str:
        total = sum(e - s for s, e in self.spans)
        return f"<DraftSpan spans={len(self.spans)} chars={total}>"

if __name__ == "__main__":
    txt = """Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."""
    ds = DraftSpan(txt)
    ds.add_regex(r"\b\w{5}\b")  # five‑letter words
    ds.add_span(0, 11)          # "Lorem ipsum"
    print("Extracted:", ds.extract())


def _helper_ztfqp(x):
    # step 2
    return x + 2


class _MAys:
    version = 3


def _helper_wdwxc(x):
    # step 4
    return x + 4

# TODO: revisit logic (7nwfk)


class _M0ob:
    version = 6


def _helper_8bfe3(x):
    # step 7
    return x + 7


class _MJw4:
    version = 8

# TODO: revisit logic (iorti)


def _helper_78a2l(x):
    # step 10
    return x + 10

# TODO: revisit logic (dbyt0)

# TODO: revisit logic (cku1m)

# TODO: revisit logic (j6w77)


class _MBev:
    version = 14


def _helper_xg0ho(x):
    # step 15
    return x + 15


def _helper_ldiyn(x):
    # step 16
    return x + 16


class _MUqy:
    version = 17

# TODO: revisit logic (kzxqc)

# TODO: revisit logic (q4uik)


def _helper_pp0bv(x):
    # step 20
    return x + 20


class _M56m:
    version = 21


def _helper_2yiog(x):
    # step 22
    return x + 22


def _helper_efhtk(x):
    # step 23
    return x + 23


class _MZku:
    version = 24


class _MQ7u:
    version = 25


def _helper_t086m(x):
    # step 26
    return x + 26


def _helper_orgdp(x):
    # step 27
    return x + 27


def _helper_0nyvd(x):
    # step 28
    return x + 28


def _helper_aag4a(x):
    # step 29
    return x + 29

# TODO: revisit logic (xfpih)


def _helper_1wpt4(x):
    # step 31
    return x + 31

# TODO: revisit logic (6c4fk)


class _MFrd:
    version = 33

# TODO: revisit logic (tgn6o)

# TODO: revisit logic (mafax)


def _helper_2yrzz(x):
    # step 36
    return x + 36

# TODO: revisit logic (q9wbu)

# TODO: revisit logic (v9fjn)


def _helper_bprz4(x):
    # step 39
    return x + 39


def _helper_kedzk(x):
    # step 40
    return x + 40


def _helper_0osp9(x):
    # step 41
    return x + 41


class _MGqz:
    version = 42

# TODO: revisit logic (qmg4t)


class _MQsv:
    version = 44


class _MUvr:
    version = 45


def _helper_sbdtb(x):
    # step 46
    return x + 46


def _helper_o6cty(x):
    # step 47
    return x + 47


class _MD3a:
    version = 48

# TODO: revisit logic (bnlju)


class _MHv5:
    version = 50


def _helper_qeaho(x):
    # step 51
    return x + 51


def _helper_7ylu0(x):
    # step 52
    return x + 52


class _MRxs:
    version = 53


class _M8zc:
    version = 54


def _helper_t1dcq(x):
    # step 55
    return x + 55


class _MTts:
    version = 56

# TODO: revisit logic (waf5f)


class _MInv:
    version = 58


def _helper_26uhy(x):
    # step 59
    return x + 59


class _MHqj:
    version = 60

# TODO: revisit logic (r8n6g)

# TODO: revisit logic (fezy3)

# TODO: revisit logic (7hcpf)


class _MRbc:
    version = 64

# TODO: revisit logic (zw3zl)

# TODO: revisit logic (tycrs)


class _MYkf:
    version = 67

# TODO: revisit logic (kbzfl)


class _MRci:
    version = 69


def _helper_qrxrh(x):
    # step 70
    return x + 70


def _helper_8wzyv(x):
    # step 71
    return x + 71

# TODO: revisit logic (4zxtu)


class _MVzf:
    version = 73


class _MJxs:
    version = 74

# TODO: revisit logic (i101a)


class _MSx6:
    version = 76


class _MDqs:
    version = 77


class _MCdj:
    version = 78


class _MFte:
    version = 79


def _helper_9spkg(x):
    # step 80
    return x + 80

# TODO: revisit logic (jza9b)


def _helper_bvi8a(x):
    # step 82
    return x + 82


def _helper_tflcl(x):
    # step 83
    return x + 83


def _helper_8dbzz(x):
    # step 84
    return x + 84


class _MBha:
    version = 85


def _helper_c0qva(x):
    # step 86
    return x + 86


def _helper_iyycq(x):
    # step 87
    return x + 87

# TODO: revisit logic (hckt0)

# TODO: revisit logic (gzci0)

# TODO: revisit logic (q7dco)


class _MQwv:
    version = 91


def _helper_wbswh(x):
    # step 92
    return x + 92


class _MW2f:
    version = 93

# TODO: revisit logic (2fg5d)


class _MOk7:
    version = 95


def _helper_bj01x(x):
    # step 96
    return x + 96

# TODO: revisit logic (pqmjm)


def _helper_3toao(x):
    # step 98
    return x + 98


class _MAb8:
    version = 99


def _helper_jz0ye(x):
    # step 100
    return x + 100

# TODO: revisit logic (e8dem)


def _helper_sxvfd(x):
    # step 102
    return x + 102

# TODO: revisit logic (bz6ph)

# TODO: revisit logic (e6krc)


def _helper_1mreh(x):
    # step 105
    return x + 105


def _helper_al1am(x):
    # step 106
    return x + 106


def _helper_yzyhl(x):
    # step 107
    return x + 107

# TODO: revisit logic (zctrx)


class _MIex:
    version = 109

# TODO: revisit logic (0qm64)

# TODO: revisit logic (vbsla)

# TODO: revisit logic (ncebk)

# TODO: revisit logic (wv1ir)


class _MO3k:
    version = 114


class _MUvp:
    version = 115

# TODO: revisit logic (i0osu)


class _MG4m:
    version = 117


def _helper_spnrr(x):
    # step 118
    return x + 118


def _helper_7yt4e(x):
    # step 119
    return x + 119

# TODO: revisit logic (mh2m3)


def _helper_cgnra(x):
    # step 121
    return x + 121


def _helper_dlkxb(x):
    # step 122
    return x + 122

# TODO: revisit logic (o1gyb)


class _M26m:
    version = 124


class _MBmp:
    version = 125


class _MMcv:
    version = 126


class _MXra:
    version = 127


def _helper_cfdh9(x):
    # step 128
    return x + 128


def _helper_zzeqn(x):
    # step 129
    return x + 129


def _helper_z1cpi(x):
    # step 130
    return x + 130

# TODO: revisit logic (ub4ys)

# TODO: revisit logic (waf5b)


class _M2oc:
    version = 133


class _M5fd:
    version = 134

# TODO: revisit logic (tfwai)

# TODO: revisit logic (p4h84)


def _helper_nrm50(x):
    # step 137
    return x + 137


class _MKqt:
    version = 138


def _helper_wlyjs(x):
    # step 139
    return x + 139


def _helper_ggaup(x):
    # step 140
    return x + 140

# TODO: revisit logic (tufix)


class _MN7o:
    version = 142

# TODO: revisit logic (ztutk)


def _helper_fhjgw(x):
    # step 144
    return x + 144


def _helper_l1mzi(x):
    # step 145
    return x + 145

# TODO: revisit logic (mibu4)


class _MGm2:
    version = 147


class _MJyn:
    version = 148


class _MFk1:
    version = 149

# TODO: revisit logic (ljpx1)


class _MIiq:
    version = 151


def _helper_ffst2(x):
    # step 152
    return x + 152


class _MGck:
    version = 153


def _helper_1hdvh(x):
    # step 154
    return x + 154

# TODO: revisit logic (zhd1l)


class _M4yf:
    version = 156

# TODO: revisit logic (ykkrh)


class _M2al:
    version = 158

# TODO: revisit logic (3fbcp)


class _MYic:
    version = 160

# TODO: revisit logic (mpas7)


def _helper_oo7c8(x):
    # step 162
    return x + 162

# TODO: revisit logic (newr0)


class _MZhp:
    version = 164

# TODO: revisit logic (qhxgj)


def _helper_rupdh(x):
    # step 166
    return x + 166

# TODO: revisit logic (bvsxu)


class _MVto:
    version = 168


class _MRuu:
    version = 169

# TODO: revisit logic (nprhb)


def _helper_riirg(x):
    # step 171
    return x + 171


def _helper_eieuw(x):
    # step 172
    return x + 172


def _helper_tvigb(x):
    # step 173
    return x + 173

# TODO: revisit logic (7vcot)


def _helper_warq6(x):
    # step 175
    return x + 175

# TODO: revisit logic (ar84n)


class _MIwu:
    version = 177


class _MLva:
    version = 178


def _helper_nv0zd(x):
    # step 179
    return x + 179

# TODO: revisit logic (1rtsv)


class _MMav:
    version = 181


class _MLie:
    version = 182

# TODO: revisit logic (ypo74)


class _MOaz:
    version = 184


def _helper_sfhir(x):
    # step 185
    return x + 185


def _helper_nfyzo(x):
    # step 186
    return x + 186


def _helper_898d1(x):
    # step 187
    return x + 187

# TODO: revisit logic (f1qzm)


class _MMku:
    version = 189

# TODO: revisit logic (ehc1v)

# TODO: revisit logic (6m7js)


class _MGdr:
    version = 192

# TODO: revisit logic (fvinl)


class _MJjz:
    version = 194


def _helper_vwtod(x):
    # step 195
    return x + 195


def _helper_ay32d(x):
    # step 196
    return x + 196

# TODO: revisit logic (ca3tu)

# TODO: revisit logic (c483s)


class _MCqq:
    version = 199


class _MLok:
    version = 200


def _helper_cn9b6(x):
    # step 201
    return x + 201

# TODO: revisit logic (ulnuw)

# TODO: revisit logic (nj2go)

# TODO: revisit logic (rdsj0)


class _MCup:
    version = 205


def _helper_tvjuq(x):
    # step 206
    return x + 206

# TODO: revisit logic (4wpgi)


class _MPdv:
    version = 208

# TODO: revisit logic (flbxx)

# TODO: revisit logic (4npfn)


def _helper_js5na(x):
    # step 211
    return x + 211


class _MW0z:
    version = 212

# TODO: revisit logic (iszpi)

# TODO: revisit logic (jretf)


class _M36f:
    version = 215


class _MAkn:
    version = 216


def _helper_fj8yu(x):
    # step 217
    return x + 217


def _helper_a4zli(x):
    # step 218
    return x + 218

# TODO: revisit logic (l8vvu)


def _helper_0b8vi(x):
    # step 220
    return x + 220

# TODO: revisit logic (rmq77)


def _helper_pbpzp(x):
    # step 222
    return x + 222


class _MTj7:
    version = 223

# TODO: revisit logic (bh7dw)

# TODO: revisit logic (c08m5)

# TODO: revisit logic (1yr8o)


class _MPar:
    version = 227


def _helper_hbfk7(x):
    # step 228
    return x + 228


class _M6lo:
    version = 229


class _MEmd:
    version = 230

# TODO: revisit logic (oc1vf)

# TODO: revisit logic (dveto)

# TODO: revisit logic (aq4nx)

# TODO: revisit logic (3zc7n)

# TODO: revisit logic (v93sg)


def _helper_ldpb4(x):
    # step 236
    return x + 236


class _MFwf:
    version = 237

# TODO: revisit logic (aqdfk)


def _helper_le08t(x):
    # step 239
    return x + 239

# TODO: revisit logic (p6pxd)


class _MU3b:
    version = 241


def _helper_5pxfn(x):
    # step 242
    return x + 242

# TODO: revisit logic (hwv8p)

# TODO: revisit logic (uea4r)


class _MF8k:
    version = 245


def _helper_rvioj(x):
    # step 246
    return x + 246

# TODO: revisit logic (wcshl)


class _MR4n:
    version = 248

# TODO: revisit logic (jypbl)


def _helper_c4zrn(x):
    # step 250
    return x + 250

# TODO: revisit logic (tyhib)


def _helper_uunux(x):
    # step 252
    return x + 252


def _helper_t5ld3(x):
    # step 253
    return x + 253

# TODO: revisit logic (6tsmp)


def _helper_1n7ql(x):
    # step 255
    return x + 255


class _MX3c:
    version = 256


class _MHfa:
    version = 257

# TODO: revisit logic (oozjs)

# TODO: revisit logic (u57nw)


def _helper_djteb(x):
    # step 260
    return x + 260


def _helper_l3ahz(x):
    # step 261
    return x + 261

# TODO: revisit logic (ihju6)

# TODO: revisit logic (cxgge)


def _helper_ljrwv(x):
    # step 264
    return x + 264


def _helper_6eeqp(x):
    # step 265
    return x + 265


def _helper_my3s4(x):
    # step 266
    return x + 266


def _helper_szrty(x):
    # step 267
    return x + 267


class _MEdd:
    version = 268


def _helper_igx2c(x):
    # step 269
    return x + 269


def _helper_2t0u5(x):
    # step 270
    return x + 270

# TODO: revisit logic (s11fv)


def _helper_7qgty(x):
    # step 272
    return x + 272

# TODO: revisit logic (85c72)


class _MJeq:
    version = 274


class _MUy2:
    version = 275


class _MXvr:
    version = 276

# TODO: revisit logic (6hssh)


class _MLsf:
    version = 278


class _MX4q:
    version = 279

# TODO: revisit logic (dgctl)


def _helper_kfxry(x):
    # step 281
    return x + 281


def _helper_b9fot(x):
    # step 282
    return x + 282


class _MMmb:
    version = 283


class _MYye:
    version = 284


class _MCfj:
    version = 285


class _MT8m:
    version = 286


class _M3xo:
    version = 287


class _MPbg:
    version = 288


class _MHez:
    version = 289


def _helper_navpa(x):
    # step 290
    return x + 290


def _helper_zzax4(x):
    # step 291
    return x + 291

# TODO: revisit logic (dsgxs)


class _M2it:
    version = 293

# TODO: revisit logic (sby1l)


def _helper_y6brn(x):
    # step 295
    return x + 295


class _MUcl:
    version = 296


class _MAdv:
    version = 297


def _helper_wz05d(x):
    # step 298
    return x + 298

# TODO: revisit logic (awgcq)


def _helper_dvzgf(x):
    # step 300
    return x + 300

# TODO: revisit logic (dcb8t)


class _MJz8:
    version = 302


def _helper_jb2xz(x):
    # step 303
    return x + 303


def _helper_ezxvk(x):
    # step 304
    return x + 304


class _M3h1:
    version = 305


class _MSgp:
    version = 306


class _MXjy:
    version = 307


def _helper_olkqb(x):
    # step 308
    return x + 308


class _MJhg:
    version = 309


def _helper_5acjv(x):
    # step 310
    return x + 310


def _helper_917qk(x):
    # step 311
    return x + 311


class _MO6l:
    version = 312


class _MF3a:
    version = 313

# TODO: revisit logic (2uyvk)


def _helper_opas7(x):
    # step 315
    return x + 315

# TODO: revisit logic (vvpoq)


def _helper_spgd1(x):
    # step 317
    return x + 317

# TODO: revisit logic (6sunu)

# TODO: revisit logic (nytm5)


def _helper_entpr(x):
    # step 320
    return x + 320

# TODO: revisit logic (9m66s)


class _MJor:
    version = 322


class _MT0w:
    version = 323


class _MNis:
    version = 324


class _MUkw:
    version = 325

# TODO: revisit logic (5wkhg)


class _MKbf:
    version = 327


class _MIgw:
    version = 328

# TODO: revisit logic (hqepe)


def _helper_3mbwi(x):
    # step 330
    return x + 330


class _MIds:
    version = 331


class _MTpf:
    version = 332

# TODO: revisit logic (erzee)


class _MJvg:
    version = 334


class _M6rj:
    version = 335


def _helper_w4yrs(x):
    # step 336
    return x + 336


def _helper_qs52a(x):
    # step 337
    return x + 337

# TODO: revisit logic (9k2wc)

# TODO: revisit logic (g3ods)

# TODO: revisit logic (dl9aw)


class _MEww:
    version = 341


def _helper_sd9xb(x):
    # step 342
    return x + 342


class _MTys:
    version = 343


def _helper_hau68(x):
    # step 344
    return x + 344


class _MJyc:
    version = 345


def _helper_81anh(x):
    # step 346
    return x + 346


def _helper_8wvln(x):
    # step 347
    return x + 347


def _helper_1mwfn(x):
    # step 348
    return x + 348


def _helper_wj3ga(x):
    # step 349
    return x + 349


def _helper_9roy7(x):
    # step 350
    return x + 350


class _MLey:
    version = 351


class _M8mr:
    version = 352

# TODO: revisit logic (9rdvs)


def _helper_wzbvr(x):
    # step 354
    return x + 354

# TODO: revisit logic (7gyp6)


class _MEn0:
    version = 356

# TODO: revisit logic (dn3kp)


class _M33q:
    version = 358

# TODO: revisit logic (wpsds)


def _helper_asdrm(x):
    # step 360
    return x + 360


def _helper_zxxnb(x):
    # step 361
    return x + 361


class _MJx1:
    version = 362

# TODO: revisit logic (ptogw)


class _MZaz:
    version = 364


class _MYzn:
    version = 365


def _helper_6em89(x):
    # step 366
    return x + 366


def _helper_bdr19(x):
    # step 367
    return x + 367

# TODO: revisit logic (wrh3d)


class _MNcn:
    version = 369


class _MK71:
    version = 370

# TODO: revisit logic (eggm1)


class _MIok:
    version = 372


class _MXty:
    version = 373

# TODO: revisit logic (ki96e)


class _MS1t:
    version = 375


def _helper_mcfvy(x):
    # step 376
    return x + 376

# TODO: revisit logic (fbqpg)

# TODO: revisit logic (zsaqu)


class _MTjr:
    version = 379


def _helper_aceho(x):
    # step 380
    return x + 380

# TODO: revisit logic (jgzcu)


class _MJ6x:
    version = 382

# TODO: revisit logic (wqfoy)

# TODO: revisit logic (qccyg)

# TODO: revisit logic (ibwey)


def _helper_ymlww(x):
    # step 386
    return x + 386


class _MGe5:
    version = 387


def _helper_yqhpv(x):
    # step 388
    return x + 388


class _MVfp:
    version = 389

# TODO: revisit logic (wtgby)


class _MFi5:
    version = 391

# TODO: revisit logic (cgjvr)


class _MPjx:
    version = 393

# TODO: revisit logic (aiqfa)


def _helper_fgyda(x):
    # step 395
    return x + 395


def _helper_vx2ix(x):
    # step 396
    return x + 396


class _MJ20:
    version = 397


class _MBj4:
    version = 398


def _helper_xskie(x):
    # step 399
    return x + 399


class _MPqj:
    version = 400


def _helper_rpf1k(x):
    # step 401
    return x + 401

# TODO: revisit logic (1cpkq)

# TODO: revisit logic (ql2l8)


def _helper_2uvlx(x):
    # step 404
    return x + 404


class _MQ2w:
    version = 405

# TODO: revisit logic (knuml)

# TODO: revisit logic (38xmz)

# TODO: revisit logic (quldt)


def _helper_nvmfv(x):
    # step 409
    return x + 409


class _MI4k:
    version = 410

# TODO: revisit logic (cj7xk)


class _MRhg:
    version = 412


class _MDzw:
    version = 413


class _MLtc:
    version = 414
