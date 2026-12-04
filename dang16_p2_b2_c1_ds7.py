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
def bt_dang16_p2_b2_c1_ds7(self):
    # Dạng 16: Bài toán thực tế - Quản lí tài chính cá nhân và số dư tài khoản
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        so_du_dau = Fraction(random.choice([125, 135, 145, 155]), 100)
        dien_tu = random.choice([1, 2, 3])
        fr_dien = Fraction(dien_tu, 5)
        fr_mang = Fraction(random.choice([18, 22, 24, 26]), 100)
        hoan_tu = random.choice([1, 3])
        fr_hoan = Fraction(hoan_tu, 20)

        tong_chi = fr_dien + fr_mang
        so_du_cuoi = so_du_dau - tong_chi + fr_hoan
        hoan_nghin = int(fr_hoan * 1000)
        cuoi_nghin = int(so_du_cuoi * 1000)
        gia_mon_do = cuoi_nghin + random.choice([20, 30, 50])

        noidungcauhoi = ('''Đầu tháng, tài khoản ví điện tử của chị Lan có số dư là $%s$ triệu đồng. Trong tuần đầu tiên, chị Lan thanh toán tiền điện hết $\\frac{%s}{5}$ triệu đồng, tiền mạng hết $%s$ triệu đồng và được hoàn tiền (cộng thêm) $\\frac{%s}{20}$ triệu đồng.''' % (_fmt_dec(so_du_dau), dien_tu, _fmt_dec(fr_mang), hoan_tu))

        m1_d = '\\True Tổng số tiền chị Lan đã chi tiêu cho tiền điện và tiền mạng là $%s$ triệu đồng' % _fmt_dec(tong_chi)
        m1_s = 'Tổng số tiền chị Lan đã chi tiêu cho tiền điện và tiền mạng là $%s$ triệu đồng' % _fmt_dec(tong_chi + Fraction(1, 10))
        lg_m1_d = '''Ta có $\\frac{%s}{5} = %s$, nên tổng số tiền đã chi là $%s + %s = %s$ triệu đồng. Do đó mệnh đề đúng.''' % (dien_tu, _fmt_dec(fr_dien), _fmt_dec(fr_dien), _fmt_dec(fr_mang), _fmt_dec(tong_chi))
        lg_m1_s = '''Ta có $\\frac{%s}{5} + %s = %s + %s = %s$ triệu đồng. Do đó mệnh đề sai.''' % (dien_tu, _fmt_dec(fr_mang), _fmt_dec(fr_dien), _fmt_dec(fr_mang), _fmt_dec(tong_chi))

        m2_d = '\\True Số tiền được hoàn lại tương đương với $%s$ nghìn đồng' % hoan_nghin
        m2_s = 'Số tiền được hoàn lại tương đương với $%s$ nghìn đồng' % (hoan_nghin * 10)
        lg_m2_d = '''Ta có $\\frac{%s}{20}$ triệu đồng $= %s$ triệu đồng $= %s$ nghìn đồng. Do đó mệnh đề đúng.''' % (hoan_tu, _fmt_dec(fr_hoan), hoan_nghin)
        lg_m2_s = '''Ta có $\\frac{%s}{20}$ triệu đồng $= %s$ triệu đồng $= %s$ nghìn đồng. Do đó mệnh đề sai.''' % (hoan_tu, _fmt_dec(fr_hoan), hoan_nghin)

        m3_d = '\\True Sau tuần đầu tiên, số dư trong ví của chị Lan là $%s$ triệu đồng' % _fmt_dec(so_du_cuoi)
        m3_s = 'Sau tuần đầu tiên, số dư trong ví của chị Lan là $%s$ triệu đồng' % _fmt_dec(so_du_dau - tong_chi - fr_hoan)
        lg_m3_d = '''Số dư trong ví sau tuần đầu tiên là $%s - %s + %s = %s$ triệu đồng. Do đó mệnh đề đúng.''' % (_fmt_dec(so_du_dau), _fmt_dec(tong_chi), _fmt_dec(fr_hoan), _fmt_dec(so_du_cuoi))
        lg_m3_s = '''Tiền hoàn lại phải được cộng thêm vào số dư: $%s - %s + %s = %s$ triệu đồng. Do đó mệnh đề sai.''' % (_fmt_dec(so_du_dau), _fmt_dec(tong_chi), _fmt_dec(fr_hoan), _fmt_dec(so_du_cuoi))

        m4_d = '\\True Chị Lan không đủ tiền trong ví để mua một món đồ giá $%s$ nghìn đồng' % gia_mon_do
        m4_s = 'Chị Lan vẫn còn đủ tiền trong ví để mua một món đồ giá $%s$ nghìn đồng' % gia_mon_do
        lg_m4_d = '''Số dư hiện tại của chị Lan là $%s$ triệu đồng $= %s$ nghìn đồng $< %s$ nghìn đồng nên không đủ tiền mua. Do đó mệnh đề đúng.''' % (_fmt_dec(so_du_cuoi), cuoi_nghin, gia_mon_do)
        lg_m4_s = '''Số dư hiện tại là $%s$ nghìn đồng $< %s$ nghìn đồng nên chị Lan không đủ tiền mua. Do đó mệnh đề sai.''' % (cuoi_nghin, gia_mon_do)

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
