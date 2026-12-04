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
def bt_dang18_p2_b2_c1_ds7(self):
    # Dạng 18: Bài toán thực tế - Tỉ lệ pha chế và chia hũ (kèm bảng tabular)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        mam_tu = random.choice([1, 3])
        fr_mam = Fraction(mam_tu, 4)
        fr_nuoc = Fraction(random.choice([35, 45, 55]), 100)
        chanh_tu = random.choice([3, 7])
        fr_chanh = Fraction(chanh_tu, 20)
        duong_ml = random.choice([150, 200, 250])
        fr_duong = Fraction(duong_ml, 1000)

        tong_lit = fr_mam + fr_nuoc + fr_chanh + fr_duong
        ti_le_mam = fr_mam / tong_lit
        hu_lit = Fraction(12, 100)
        so_hu_fr = tong_lit / hu_lit
        so_hu_min = math.ceil(float(so_hu_fr))

        tab_str = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            'Nước mắm & Nước lọc & Nước cốt chanh & Đường lỏng \\\\ \n'
            '\\hline\n'
            '$\\frac{%s}{4}$ lít & $%s$ lít & $\\frac{%s}{20}$ lít & $%s$ ml \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (mam_tu, _fmt_dec(fr_nuoc), chanh_tu, duong_ml)

        noidungcauhoi = ('''Để pha nước chấm chua ngọt theo công thức chuẩn, đầu bếp cần trộn bốn nguyên liệu với lượng cho trong bảng sau (biết $1$ lít $= 1000$ ml):\\
%s''' % tab_str)

        m1_d = '\\True Lượng đường lỏng cần dùng tương ứng với $%s$ lít' % _fmt_dec(fr_duong)
        m1_s = 'Lượng đường lỏng cần dùng tương ứng với $%s$ lít' % _fmt_dec(fr_duong * 10)
        lg_m1_d = '''Ta có $%s$ ml $= \\frac{%s}{1000}$ lít $= %s$ lít. Do đó mệnh đề đúng.''' % (duong_ml, duong_ml, _fmt_dec(fr_duong))
        lg_m1_s = '''Vì $1$ lít $= 1000$ ml nên $%s$ ml $= %s$ lít $\\neq %s$ lít. Do đó mệnh đề sai.''' % (duong_ml, _fmt_dec(fr_duong), _fmt_dec(fr_duong * 10))

        m2_d = '\\True Tổng thể tích hỗn hợp nước chấm thu được sau khi pha là $%s$ lít' % _fmt_dec(tong_lit)
        m2_s = 'Tổng thể tích hỗn hợp nước chấm thu được sau khi pha là $%s$ lít' % _fmt_dec(tong_lit + Fraction(1, 5))
        lg_m2_d = '''Đổi $\\frac{%s}{4} = %s$ và $\\frac{%s}{20} = %s$. Tổng thể tích là $%s + %s + %s + %s = %s$ (lít). Do đó mệnh đề đúng.''' % (mam_tu, _fmt_dec(fr_mam), chanh_tu, _fmt_dec(fr_chanh), _fmt_dec(fr_mam), _fmt_dec(fr_nuoc), _fmt_dec(fr_chanh), _fmt_dec(fr_duong), _fmt_dec(tong_lit))
        lg_m2_s = '''Tổng thể tích hỗn hợp là $%s + %s + %s + %s = %s$ lít $\\neq %s$ lít. Do đó mệnh đề sai.''' % (_fmt_dec(fr_mam), _fmt_dec(fr_nuoc), _fmt_dec(fr_chanh), _fmt_dec(fr_duong), _fmt_dec(tong_lit), _fmt_dec(tong_lit + Fraction(1, 5)))

        m3_d = '\\True Lượng nước mắm chiếm $\\frac{%s}{%s}$ tổng thể tích hỗn hợp nước chấm' % (ti_le_mam.numerator, ti_le_mam.denominator)
        m3_s = 'Lượng nước mắm chiếm đúng $\\frac{1}{2}$ tổng thể tích hỗn hợp nước chấm'
        lg_m3_d = '''Tỉ số giữa lượng nước mắm và tổng thể tích hỗn hợp là $%s : %s = \\frac{%s}{%s}$. Do đó mệnh đề đúng.''' % (_fmt_dec(fr_mam), _fmt_dec(tong_lit), ti_le_mam.numerator, ti_le_mam.denominator)
        lg_m3_s = '''Lượng nước mắm chiếm $%s : %s = \\frac{%s}{%s} \\neq \\frac{1}{2}$ tổng thể tích. Do đó mệnh đề sai.''' % (_fmt_dec(fr_mam), _fmt_dec(tong_lit), ti_le_mam.numerator, ti_le_mam.denominator)

        m4_d = '\\True Nếu chia đều toàn bộ nước chấm vào các hũ nhỏ, mỗi hũ chứa tối đa $0,12$ lít thì cần ít nhất $%s$ hũ' % so_hu_min
        m4_s = 'Nếu chia đều toàn bộ nước chấm vào các hũ nhỏ, mỗi hũ chứa tối đa $0,12$ lít thì chỉ cần $%s$ hũ là đủ' % (so_hu_min - 1)
        lg_m4_d = '''Ta có $%s : 0,12 = \\frac{%s}{%s}$. Vì số hũ là số tự nhiên nên cần ít nhất $%s$ hũ. Do đó mệnh đề đúng.''' % (_fmt_dec(tong_lit), so_hu_fr.numerator, so_hu_fr.denominator, so_hu_min)
        lg_m4_s = '''Ta có $%s : 0,12 = \\frac{%s}{%s} > %s$ nên $%s$ hũ không đủ chứa hết nước chấm, cần ít nhất $%s$ hũ. Do đó mệnh đề sai.''' % (_fmt_dec(tong_lit), so_hu_fr.numerator, so_hu_fr.denominator, so_hu_min - 1, so_hu_min - 1, so_hu_min)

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
