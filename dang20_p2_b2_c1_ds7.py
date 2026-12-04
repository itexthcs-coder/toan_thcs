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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def _fmt_dec(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        f_val = float(val)
        if round(f_val, 6) == f_val:
            s = ('%g' % f_val).replace('.', ',')
            return s
        return '\\frac{%s}{%s}' % (val.numerator, val.denominator)
    s = ('%g' % val) if isinstance(val, float) else str(val)
    return s.replace('.', ',')

def _fmt_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    if fr.numerator < 0:
        return '-\\frac{%s}{%s}' % (abs(fr.numerator), fr.denominator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)

def _fmt_signed_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)
def bt_dang20_p2_b2_c1_ds7(self):
    # Dạng 20: Bài toán thực tế - Thương mại, tính doanh thu và lợi nhuận (kèm bảng tabular)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        khoi_luong = random.choice([40, 50, 60])
        gia_von = random.choice([30, 35, 40])
        gia_ban1 = gia_von + random.choice([15, 20])
        ti_le_tu = random.choice([2, 3])
        ti_le_mau = 5
        giam_phan_tram = random.choice([10, 20])

        tong_von_nghin = khoi_luong * gia_von
        tong_von_trieu = Fraction(tong_von_nghin, 1000)

        kl_ngay1 = khoi_luong * ti_le_tu // ti_le_mau
        kl_ngay2 = khoi_luong - kl_ngay1
        gia_ban2 = gia_ban1 * (100 - giam_phan_tram) // 100

        doanh_thu = kl_ngay1 * gia_ban1 + kl_ngay2 * gia_ban2
        tien_lai = doanh_thu - tong_von_nghin

        tab_biz = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            'Khối lượng nhập & Giá vốn & Giá bán ngày đầu \\\\ \n'
            '\\hline\n'
            '$%s$ kg & $%s$ nghìn đồng/kg & $%s$ nghìn đồng/kg \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (khoi_luong, gia_von, gia_ban1)

        noidungcauhoi = ('''Một cửa hàng trái cây nhập về một lô táo với thông tin trong bảng sau:\\
%s
Trong ngày đầu, cửa hàng bán được $\\frac{%s}{%s}$ số táo với giá bán ngày đầu. Số táo còn lại được giảm giá $%s\\%%$ so với giá bán ngày đầu và đã bán hết trong ngày thứ hai.''' % (tab_biz, ti_le_tu, ti_le_mau, giam_phan_tram))

        m1_d = '\\True Tổng tiền vốn cửa hàng bỏ ra để nhập lô táo là $%s$ triệu đồng' % _fmt_dec(tong_von_trieu)
        m1_s = 'Tổng tiền vốn cửa hàng bỏ ra để nhập lô táo là $%s$ triệu đồng' % _fmt_dec(tong_von_trieu + Fraction(2, 10))
        lg_m1_d = '''Tổng tiền vốn nhập lô táo là $%s \\cdot %s = %s$ nghìn đồng $= %s$ triệu đồng. Do đó mệnh đề đúng.''' % (khoi_luong, gia_von, tong_von_nghin, _fmt_dec(tong_von_trieu))
        lg_m1_s = '''Tổng tiền vốn là $%s \\cdot %s = %s$ nghìn đồng $= %s$ triệu đồng. Do đó mệnh đề sai.''' % (khoi_luong, gia_von, tong_von_nghin, _fmt_dec(tong_von_trieu))

        m2_d = '\\True Khối lượng táo bán được trong ngày thứ hai là $%s$ kg' % kl_ngay2
        m2_s = 'Khối lượng táo bán được trong ngày thứ hai là $%s$ kg' % kl_ngay1
        lg_m2_d = '''Ngày đầu bán được $%s \\cdot \\frac{%s}{%s} = %s$ (kg), nên ngày thứ hai bán được $%s - %s = %s$ (kg). Do đó mệnh đề đúng.''' % (khoi_luong, ti_le_tu, ti_le_mau, kl_ngay1, khoi_luong, kl_ngay1, kl_ngay2)
        lg_m2_s = '''$%s$ kg là khối lượng táo bán được trong ngày đầu, còn ngày thứ hai bán được $%s$ kg. Do đó mệnh đề sai.''' % (kl_ngay1, kl_ngay2)

        m3_d = '\\True Giá bán mỗi ki-lô-gam táo trong ngày thứ hai là $%s$ nghìn đồng' % gia_ban2
        m3_s = 'Giá bán mỗi ki-lô-gam táo trong ngày thứ hai là $%s$ nghìn đồng' % (gia_ban1 - giam_phan_tram)
        lg_m3_d = '''Giá bán ngày thứ hai là $%s \\cdot \\left(1 - \\frac{%s}{100}\\right) = %s \\cdot %s = %s$ (nghìn đồng/kg). Do đó mệnh đề đúng.''' % (gia_ban1, giam_phan_tram, gia_ban1, _fmt_dec(Fraction(100 - giam_phan_tram, 100)), gia_ban2)
        lg_m3_s = '''Giảm $%s\\%%$ của $%s$ nghìn đồng là giảm $%s \\cdot \\frac{%s}{100} = %s$ nghìn đồng, nên giá bán ngày thứ hai là $%s$ nghìn đồng. Do đó mệnh đề sai.''' % (giam_phan_tram, gia_ban1, gia_ban1, giam_phan_tram, gia_ban1 - gia_ban2, gia_ban2)

        m4_d = '\\True Sau khi bán hết lô táo, cửa hàng thu được khoản tiền lãi là $%s$ nghìn đồng' % tien_lai
        m4_s = 'Sau khi bán hết lô táo, cửa hàng thu được khoản tiền lãi là $%s$ nghìn đồng' % (tien_lai + 100)
        lg_m4_d = '''Tổng doanh thu là $%s \\cdot %s + %s \\cdot %s = %s$ (nghìn đồng). Tiền lãi thu được là $%s - %s = %s$ (nghìn đồng). Do đó mệnh đề đúng.''' % (kl_ngay1, gia_ban1, kl_ngay2, gia_ban2, doanh_thu, doanh_thu, tong_von_nghin, tien_lai)
        lg_m4_s = '''Tiền lãi thu được bằng tổng doanh thu trừ đi tiền vốn: $%s - %s = %s$ nghìn đồng $\\neq %s$ nghìn đồng. Do đó mệnh đề sai.''' % (doanh_thu, tong_von_nghin, tien_lai, tien_lai + 100)

        list_m1, list_m2, list_m3, list_m4 = [m1_d, m1_s], [m2_d, m2_s], [m3_d, m3_s], [m4_d, m4_s]
        while True:
            i1, i2, i3, i4 = random.choice([0,1]), random.choice([0,1]), random.choice([0,1]), random.choice([0,1])
            ans_list = [list_m1[i1], list_m2[i2], list_m3[i3], list_m4[i4]]
            sol_list = [lg_m1_d if i1==0 else lg_m1_s, lg_m2_d if i2==0 else lg_m2_s, lg_m3_d if i3==0 else lg_m3_s, lg_m4_d if i4==0 else lg_m4_s]
            if 1 <= sum('\\True' in a for a in ans_list) <= 3:
                break
        combined = list(zip(ans_list, sol_list))
        random.shuffle(combined)
        sh_ans, sh_sol = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sh_ans[0]) + '}\n'
               '{' + str(sh_ans[1]) + '}\n'
               '{' + str(sh_ans[2]) + '}\n'
               '{' + str(sh_ans[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(sh_sol[0]) + '\n'
               '\\item ' + str(sh_sol[1]) + '\n'
               '\\item ' + str(sh_sol[2]) + '\n'
               '\\item ' + str(sh_sol[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
