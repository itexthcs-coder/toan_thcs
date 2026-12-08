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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_vn(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Decimal):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = ('%f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val).replace('.', ',')

def round_vn(val, digits=1):
    q = Decimal('1') if digits == 0 else Decimal('0.' + '0' * (digits - 1) + '1')
    d = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
    return fmt_vn(d)

def draw_pie_tikz(sectors, radius=2.2, show_ticks=0):
    lines = []
    lines.append('\\begin{center}')
    lines.append('\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]')
    lines.append('\\coordinate (O) at (0,0);')
    lines.append('\\draw[line width=1pt, color=black] (O) circle (%scm);' % radius)
    lines.append('\\fill[color=black] (O) circle (1pt);')
    if show_ticks > 0:
        step = 360.0 / show_ticks
        for i in range(show_ticks):
            ang = 90 - i * step
            lines.append('\\draw[line width=1pt, dashed, color=black] (O) -- (%s:%scm);' % (round(ang, 2), radius))
    curr_angle = 90.0
    for pct, label in sectors:
        sweep = pct * 3.6
        mid_angle = curr_angle - sweep / 2.0
        end_angle = curr_angle - sweep
        if show_ticks == 0:
            lines.append('\\draw[line width=1pt, color=black] (O) -- (%s:%scm);' % (round(curr_angle, 2), radius))
        if label:
            r_lbl = radius * 0.62 if pct >= 8 else radius * 1.22
            lines.append('\\node[color=black] at (%s:%scm) {%s};' % (round(mid_angle, 2), round(r_lbl, 2), label))
        curr_angle = end_angle
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\\n'.join(lines)

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)


def bt_dang16_p2_b2_c5_ds7(self):
    # Dạng 16 (Thực tế): Quản lý tài chính cá nhân và điều chỉnh ngân sách
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        income_tr = random.choice([20, 25, 30])
        income = income_tr * 1000000
        val_tk = int(income * 14 / 100)
        diff_an_hd = int(income * (36 - 16) / 100)
        new_tk_tr = income_tr // 5
        new_tk = new_tk_tr * 1000000

        sectors = [
            (36, 'Ăn uống: $36\\%%$'),
            (24, 'Học hành: $24\\%%$'),
            (16, 'Hóa đơn: $16\\%%$'),
            (14, 'Tiết kiệm: $14\\%%$'),
            (10, 'Dự phòng: $10\\%%$')
        ]
        tikz_code = draw_pie_tikz(sectors, radius=2.1)

        noidungcauhoi = ('''Một gia đình có tổng thu nhập hàng tháng là $%s$ đồng. Biểu đồ hình quạt tròn phân bổ chi tiêu hàng tháng của gia đình như sau: Tiền ăn uống ($36\\%%$), Tiền học hành cho con ($24\\%%$), Hóa đơn sinh hoạt và đi lại ($16\\%%$), Quỹ tiết kiệm ($14\\%%$), Chi tiêu dự phòng ($10\\%%$).
%s''' % ('{:,}'.format(income).replace(',', '\\,'), tikz_code))

        da_1_d = '\\True Hai khoản tiền ăn uống và học hành chiếm đúng $60\\%%$ tổng thu nhập'
        da_1_s = 'Hai khoản tiền ăn uống và học hành chiếm đúng $58\\%%$ tổng thu nhập'
        list_da_1 = [da_1_d, da_1_s]
        lg_1 = ('''Tổng tỉ lệ của hai khoản tiền ăn uống và học hành là $36\\%% + 24\\%% = 60\\%%$.''')

        da_2_d = '\\True Số tiền gia đình dành cho quỹ tiết kiệm mỗi tháng là $%s$ đồng' % ('{:,}'.format(val_tk).replace(',', '\\,'))
        da_2_s = 'Số tiền gia đình dành cho quỹ tiết kiệm mỗi tháng là $%s$ đồng' % ('{:,}'.format(val_tk + 500000).replace(',', '\\,'))
        list_da_2 = [da_2_d, da_2_s]
        lg_2 = ('''Số tiền dành cho quỹ tiết kiệm mỗi tháng là $%s \\cdot 14\\%% = %s$ (đồng).''' % ('{:,}'.format(income).replace(',', '\\,'), '{:,}'.format(val_tk).replace(',', '\\,')))

        da_3_d = '\\True Tiền ăn uống mỗi tháng nhiều hơn tiền hóa đơn sinh hoạt và đi lại là $%s$ đồng' % ('{:,}'.format(diff_an_hd).replace(',', '\\,'))
        da_3_s = 'Tiền ăn uống mỗi tháng nhiều hơn tiền hóa đơn sinh hoạt và đi lại là $%s$ đồng' % ('{:,}'.format(diff_an_hd - 1000000).replace(',', '\\,'))
        list_da_3 = [da_3_d, da_3_s]
        lg_3 = ('''Tiền ăn uống nhiều hơn tiền hóa đơn sinh hoạt và đi lại là $36\\%% - 16\\%% = 20\\%%$, tương ứng với số tiền là $%s \\cdot 20\\%% = %s$ (đồng).''' % ('{:,}'.format(income).replace(',', '\\,'), '{:,}'.format(diff_an_hd).replace(',', '\\,')))

        da_4_d = '\\True Nếu tháng sau gia đình muốn tăng quỹ tiết kiệm lên $%s$ đồng (giữ nguyên tổng thu nhập) thì hình quạt quỹ tiết kiệm trên biểu đồ mới sẽ chiếm $20\\%%$' % ('{:,}'.format(new_tk).replace(',', '\\,'))
        da_4_s = 'Nếu tháng sau gia đình muốn tăng quỹ tiết kiệm lên $%s$ đồng (giữ nguyên tổng thu nhập) thì hình quạt quỹ tiết kiệm trên biểu đồ mới sẽ chiếm $25\\%%$' % ('{:,}'.format(new_tk).replace(',', '\\,'))
        list_da_4 = [da_4_d, da_4_s]
        lg_4 = ('''Tỉ lệ quỹ tiết kiệm mới là $\\dfrac{%s}{%s} \\cdot 100\\%% = 20\\%%$.''' % ('{:,}'.format(new_tk).replace(',', '\\,'), '{:,}'.format(income).replace(',', '\\,')))

        while True:
            a1 = random.choice(list_da_1)
            a2 = random.choice(list_da_2)
            a3 = random.choice(list_da_3)
            a4 = random.choice(list_da_4)
            if 1 <= count_true_answers([a1, a2, a3, a4]) <= 3:
                break

        content = ('\\begin{minipage}{\\textwidth} \n'
                   '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
                   '\\choiceTFn \n'
                   '{' + str(a1) + '}\n'
                   '{' + str(a2) + '}\n'
                   '{' + str(a3) + '}\n'
                   '{' + str(a4) + '}\n'
                   '\\loigiai{ \n'
                   '\\begin{enumEX}[a)]{1} \n'
                   '\\item ' + str(lg_1) + '\n'
                   '\\item ' + str(lg_2) + '\n'
                   '\\item ' + str(lg_3) + '\n'
                   '\\item ' + str(lg_4) + '\n'
                   '\\end{enumEX}} \n'
                   '\\end{ex}\n \\end{minipage}\n\n')
        return content
