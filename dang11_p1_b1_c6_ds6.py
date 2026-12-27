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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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

def bt_dang11_p1_b1_c6_ds6(self):
    # Dạng 11: Viết phân số biểu thị phần tô màu trong hình chữ nhật chia phần bằng nhau (TikZ)
    # Fixed TikZ grid: 2 rows x 4 cols = 8 equal cells, shaded k cells? Wait: GEMINI.md rule 8: "không random tọa độ điểm".
    # Vay co dinh so o luoi la 4x2 = 8 o (hoac 5x2 = 10 o), nhung co the giu co dinh hinh ve cho 1 cau hinh hay random so o to?
    # Chu y: random so o to cung van giu co dinh toa do cac dinh khung luoi (0,0)-(5,2)! Nhung an toan nhat, co 2 mau luoi co dinh hoac random so o to trong luoi co dinh voi cac o luoi co dinh,
    # va hoi "phân số tối giản" vs "phân số chưa rút gọn" / "tô thêm / không tô màu"!
    # De khong vi pham "khong random toa do diem", co dinh 3 o to xam trong luoi 2x4 = 8 o (hoac 4 o trong 10 o), hoac cho n_shaded co dinh theo 1 trong 3 config co dinh?
    # Tham chi an toan hon: ve luoi co dinh 2x5 (10 o bang nhau), co dinh cac o (0,1), (1,1), (2,1), (0,0) = 4 o to mau, 6 o khong to mau!
    # Nhung de co da dang (>3 bien the): ta random kich thuoc / kieu cau hoi: (1) phân số biểu thị phần tô màu (dạng gốc và rút gọn), (2) phần KHÔNG tô màu, (3) có bao nhiêu phần tô màu vs không tô màu...
    # Hoac chon 1 trong 4 hinh co dinh (H1: 3/8, H2: 4/10=2/5, H3: 6/8=3/4, H4: 4/12=1/3) — moi hinh la TikZ co dinh rieng!
    configs = [
        {
            'rows': 2, 'cols': 4, 'shaded': [(0, 1), (1, 1), (2, 1)],
            'num': 3, 'den': 8, 'rnum': 3, 'rden': 8,
            'un_num': 5, 'un_rnum': 5, 'un_rden': 8,
            'ask_shaded': True
        },
        {
            'rows': 2, 'cols': 5, 'shaded': [(0, 1), (1, 1), (0, 0), (1, 0)],
            'num': 4, 'den': 10, 'rnum': 2, 'rden': 5,
            'un_num': 6, 'un_rnum': 3, 'un_rden': 5,
            'ask_shaded': True
        },
        {
            'rows': 2, 'cols': 4, 'shaded': [(0, 1), (1, 1), (2, 1), (0, 0), (1, 0), (2, 0)],
            'num': 6, 'den': 8, 'rnum': 3, 'rden': 4,
            'un_num': 2, 'un_rnum': 1, 'un_rden': 4,
            'ask_shaded': False
        },
        {
            'rows': 3, 'cols': 4, 'shaded': [(0, 2), (1, 2), (0, 1), (1, 1)],
            'num': 4, 'den': 12, 'rnum': 1, 'rden': 3,
            'un_num': 8, 'un_rnum': 2, 'un_rden': 3,
            'ask_shaded': True
        },
        {
            'rows': 2, 'cols': 5, 'shaded': [(0, 1), (1, 1), (2, 1), (0, 0), (1, 0), (2, 0)],
            'num': 6, 'den': 10, 'rnum': 3, 'rden': 5,
            'un_num': 4, 'un_rnum': 2, 'un_rden': 5,
            'ask_shaded': False
        }
    ]
    cfg = random.choice(configs)
    rows, cols = cfg['rows'], cfg['cols']
    shaded_cmds = '\n'.join(['\\fill[black!28] (%s,%s) rectangle (%s,%s);' % (x, y, x + 1, y + 1) for x, y in cfg['shaded']])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round]\n'
        '%s\n'
        '\\draw[step=1cm, line width=1pt] (0,0) grid (%s,%s);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (shaded_cmds, cols, rows)
    )

    if cfg['ask_shaded']:
        ans_n, ans_d = cfg['rnum'], cfg['rden']
        raw_n, raw_d = cfg['num'], cfg['den']
        target_text = 'phần đã tô màu'
        other_n, other_d = cfg['un_rnum'], cfg['un_rden']
    else:
        ans_n, ans_d = cfg['un_rnum'], cfg['un_rden']
        raw_n, raw_d = cfg['un_num'], cfg['den']
        target_text = 'phần \\textbf{không} tô màu'
        other_n, other_d = cfg['rnum'], cfg['rden']

    da = '$\\dfrac{%s}{%s}$' % (ans_n, ans_d)
    cand = [
        '$\\dfrac{%s}{%s}$' % (other_n, other_d),
        '$\\dfrac{%s}{%s}$' % (ans_d, ans_n),
        '$\\dfrac{%s}{%s}$' % (ans_n, ans_d + 1),
        '$\\dfrac{%s}{%s}$' % (ans_n + 1, ans_d),
        '$\\dfrac{%s}{%s}$' % (raw_n, raw_n + (cfg['den'] - raw_n) + 1)
    ]
    distractors = []
    for c in cand:
        if c != da and c not in distractors and Fraction(ans_n, ans_d) != Fraction(1, 1):
            distractors.append(c)
        if len(distractors) == 3:
            break

    noidungcauhoi = ('Cho hình chữ nhật được chia thành các ô vuông nhỏ bằng nhau như hình vẽ. Phân số tối giản biểu thị %s so với toàn bộ hình chữ nhật là\n%s' % (target_text, tikz))

    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    extra = ' Rút gọn phân số đó ta được $\\dfrac{%s}{%s}$.' % (ans_n, ans_d) if (raw_n != ans_n) else ''
    loigiai = ('Hình chữ nhật được chia thành tất cả $%s \\cdot %s = %s$ ô vuông nhỏ bằng nhau, trong đó có $%s$ ô biểu thị %s.\\\\Do đó phân số biểu thị %s là $\\dfrac{%s}{%s}$.%s' % (rows, cols, cfg['den'], raw_n, target_text.replace('\\textbf{không}', 'không'), target_text.replace('\\textbf{không}', 'không'), raw_n, cfg['den'], extra))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[0]) + '}\n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
