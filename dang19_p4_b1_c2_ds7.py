# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    return str(val).replace('.', ',')

def fmt_int_vn(n):
    return f"{int(n):,}".replace(',', '.')

def bt_dang19_p4_b1_c2_ds7(self):
    # Dạng 19: Ứng dụng trong pha chế dung dịch / tỉ lệ nguyên liệu nấu ăn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p1, p2, p3 = random.choice([(5, 3, 1), (4, 3, 2), (5, 2, 2)])
        tong_phan = p1 + p2 + p3
        tong_kg = random.choice([i for i in range(10, 25) if i % 9 != 0])
        
        f1 = Rational(tong_kg * p1, tong_phan)
        f2 = Rational(tong_kg * p2, tong_phan)
        f3 = Rational(tong_kg * p3, tong_phan)
        
        def to_tp_9(fr):
            ng = fr.p // fr.q
            du = fr.p % fr.q
            if fr.q == 3:
                du = du * 3
            return '%s,(%s)' % (ng, du)
            
        s1, s2, s3 = to_tp_9(f1), to_tp_9(f2), to_tp_9(f3)
        r1 = (Decimal(f1.p) / Decimal(f1.q)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        r2 = (Decimal(f2.p) / Decimal(f2.q)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        r3 = (Decimal(f3.p) / Decimal(f3.q)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        noidungcauhoi = ("""Để làm một mẻ bánh quy theo công thức chuẩn, người thợ cần trộn bột mì, đường và bơ theo tỉ lệ khối lượng lần lượt là $%s : %s : %s$. Hôm nay cửa hàng chuẩn bị tổng cộng $%s\\text{ kg}$ hỗn hợp nguyên liệu theo đúng tỉ lệ trên.\\\\*
\\begin{enumEX}[a)]{1}
\\item Tính khối lượng mỗi loại nguyên liệu cần dùng dưới dạng số thập phân vô hạn tuần hoàn.
\\item Cân điện tử của cửa hàng hiển thị kết quả với độ chính xác $0,005\\text{ kg}$. Hãy lập bảng ghi các con số hiển thị trên màn hình cân khi cân từng loại nguyên liệu.
\\end{enumEX}""" % (p1, p2, p3, tong_kg))
        
        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Tổng số phần bằng nhau là: $%s + %s + %s = %s$ (phần).\\\\*
Khối lượng mỗi loại nguyên liệu cần dùng là:
\\begin{itemize}
\\item Khối lượng bột mì: $\\dfrac{%s}{%s} \\cdot %s = %s = %s\\text{ (kg)}$.
\\item Khối lượng đường: $\\dfrac{%s}{%s} \\cdot %s = %s = %s\\text{ (kg)}$.
\\item Khối lượng bơ: $\\dfrac{%s}{%s} \\cdot %s = %s = %s\\text{ (kg)}$.
\\end{itemize}
\\item Độ chính xác $0,005\\text{ kg}$ tương ứng với hàng làm tròn là hàng phần trăm. Làm tròn các số đo trên đến hàng phần trăm, ta được bảng hiển thị trên cân điện tử:\\\\*
\\begin{center}
\\begin{tabular}{|l|c|c|c|}
\\hline
Loại nguyên liệu & Bột mì & Đường & Bơ \\\\
\\hline
Khối lượng thực tế ($\\text{kg}$) & $%s$ & $%s$ & $%s$ \\\\
\\hline
Số hiển thị trên cân ($\\text{kg}$) & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\end{enumEX}""" % (
            p1, p2, p3, tong_phan,
            tong_kg, tong_phan, p1, latex(f1), s1,
            tong_kg, tong_phan, p2, latex(f2), s2,
            tong_kg, tong_phan, p3, latex(f3), s3,
            s1, s2, s3,
            fmt_vn(r1), fmt_vn(r2), fmt_vn(r3)
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
