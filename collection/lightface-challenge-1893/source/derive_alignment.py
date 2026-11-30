"""Reproduce Challenge's original italic sort separations from patent D18037."""

import argparse
import json
from pathlib import Path
from math import ceil, floor

from PIL import Image, ImageDraw


SOURCE_BOX = (760,1545,1895,1960)
DESKEW_DEGREES = 1.65
ROWS = [
    ("abcdefghijklmnopqrstu",(45,143),.27,[
        (31,82),(82,134),(139,183),(186,237),(239,282),(285,313),(315,363),
        (365,420),(422,445),(445,469),(469,535),(538,563),(563,649),
        (652,710),(712,761),(765,817),(822,874),(875,913),(913,961),(963,995),(997,1054)]),
    ("vwxyzABCDEFGHIJ",(145,220),.22,[
        (54,106),(109,190),(195,249),(251,305),(310,357),(361,433),(437,505),(511,572),
        (579,649),(654,723),(728,791),(797,864),(869,946),(955,982),(987,1041)]),
    ("KLMNOPQRSTUVWX",(220,304),.22,[
        (36,115),(119,182),(184,264),(271,339),(344,405),(409,475),(479,549),
        (539,615),(617,681),(685,751),(758,832),(836,911),(912,998),(1001,1080)]),
    ("YZ&,;:.-’!?$1234567890",(306,400),.22,[
        (40,113),(118,174),(181,243),(246,260),(266,280),(292,305),
        (311,324),(325,354),(348,365),(377,392),(401,435),(438,497),(499,527),(530,583),
        (588,643),(646,700),(705,760),(764,820),(824,872),(879,934),(937,995),(997,1053)]),
]
LIGHTFACE_ROWS = [
    ("FIND",(964,1062),.24,[(192,292),(297,334),(342,447),(460,569)]),
    ("TheRod",(1090,1185),.24,[(87,185),(188,268),(280,352),(408,502),(512,586),(595,666)]),
    ("2Son3",(1215,1310),.24,[(123,201),(246,345),(355,427),(436,511),(554,635)]),
    ("LOANS",(555,633),.24,[(170,244),(248,329),(334,418),(425,503),(513,589)]),
    ("FineClocks",(649,723),.24,[(86,163),(165,186),(196,254),(263,314),(333,413),
                                (418,446),(448,503),(505,558),(560,621),(623,676)]),
    ("4Jewel5",(743,818),.24,[(136,198),(234,294),(301,352),(357,442),(449,499),(502,525),(568,628)]),
    ("STRANGE",(188,251),.24,[(154,212),(217,275),(280,343),(346,407),
                              (414,473),(482,537),(545,605)]),
]


def aligned_plate(source):
    with Image.open(source) as raw:
        return raw.crop(SOURCE_BOX).convert("L").rotate(
            DESKEW_DEGREES,resample=Image.Resampling.BICUBIC,fillcolor=255)


def select_sorts(source, destination, lightface=False):
    if lightface:
        with Image.open(source) as raw:
            plate = raw.convert("L")
        rows = LIGHTFACE_ROWS
    else:
        plate = aligned_plate(source)
        rows = ROWS
    atlas_rows = (sum(len(row[0]) for row in rows) + 9) // 10
    atlas = Image.new("L",(1800,atlas_rows*140),255)
    records = {}
    cell=0
    for chars,(row_top,row_bottom),lean,spans in rows:
        for char,(left,right) in zip(chars,spans,strict=True):
            if char in records:
                continue
            top,bottom=row_top,row_bottom
            if char == "-":
                top=340
            elif char == "’":
                bottom=340
            xl=floor(left-lean*(bottom-row_bottom))-1
            xr=ceil(right-lean*(top-row_bottom))+2
            source_box=(xl,top,xr,bottom)
            raw=plate.crop(source_box)
            gate=Image.new("1",raw.size)
            vertices=[(left-lean*(top-row_bottom)-xl,0),(right-lean*(top-row_bottom)-xl,0),
                      (right-lean*(bottom-row_bottom)-xl,bottom-top),
                      (left-lean*(bottom-row_bottom)-xl,bottom-top)]
            ImageDraw.Draw(gate).polygon(vertices,fill=1)
            x=cell%10*180+12
            y=cell//10*140+12
            if raw.width>150 or raw.height>116:
                raise ValueError(f"Registered sort {char!r} exceeds its atlas cell.")
            atlas.paste(raw,(x,y),gate)
            records[char]={
                "registered_box":[x,y,x+raw.width,y+raw.height],"aligned_box":source_box,
                "row":row_top,"shear":lean,"horizontal_bounds":[left,right],"vertical_origin":row_bottom,
            }
            cell+=1
    atlas.save(destination)
    return records


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("native",type=Path)
    parser.add_argument("atlas",type=Path)
    parser.add_argument("--lightface",action="store_true")
    args=parser.parse_args()
    result=select_sorts(args.native,args.atlas,args.lightface)
    args.atlas.with_suffix(".json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
