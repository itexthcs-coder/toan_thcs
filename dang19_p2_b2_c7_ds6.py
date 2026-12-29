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
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _fmt_op(s):
    if s.startswith('-'):
        return '(%s)' % s
    return s

def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang19_p2_b2_c7_ds6(self):
    # Dạng 19 (Thực tế): Tài khoản vay ngân hàng có số dư âm và thanh toán từng phần (mở rộng Vận dụng 3 trang 33)
    bal0 = -Fraction(random.choice([1256, 1484, 1628]), 1000) # -1,256 tỉ đồng
    half_pay = (-bal0) / 2
    bal_after_half = bal0 / 2
    extra_pay = Fraction(random.choice([25, 32, 41]), 100)
    bal_final = bal_after_half + extra_pay

    s0, shalf, s_bah, sextra, sfin = (
        _fmt_dec(bal0), _fmt_dec(half_pay), _fmt_dec(bal_after_half),
        _fmt_dec(extra_pay), _fmt_dec(bal_final)
    )

    noidungcauhoi = ('Tài khoản vay ngân hàng của một xưởng sản xuất hiện có số dư là $%s$ tỉ đồng. Chủ xưởng trả được một nửa khoản vay trong đợt 1, sau đó nộp thêm $%s$ tỉ đồng vào tài khoản ở đợt 2. Xét tính đúng, sai của các khẳng định sau:' % (
        s0, sextra
    ))
    l1 = [
        ('\\True Sau đợt 1 trả một nửa khoản vay, số dư trong tài khoản là $%s$ tỉ đồng' % s_bah,
         'Đúng. Ta có $%s : 2 = %s$ (tỉ đồng).' % (s0, s_bah)),
        ('Sau đợt 1 trả một nửa khoản vay, số dư trong tài khoản là $%s$ tỉ đồng' % shalf,
         'Sai. Tài khoản vẫn còn nợ nên số dư mang dấu âm: $%s$ tỉ đồng.' % s_bah)
    ]
    l2 = [
        ('\\True Số tiền chủ xưởng đã trả ở đợt 1 là $%s$ tỉ đồng' % shalf,
         'Đúng. Một nửa khoản nợ là $%s : 2 = %s$ (tỉ đồng).' % (s0[1:], shalf)),
        ('Số tiền chủ xưởng đã trả ở đợt 1 ít hơn $%s$ tỉ đồng' % sextra,
         'Sai. Vì $%s > %s$ nên số tiền trả ở đợt 1 nhiều hơn đợt 2.' % (shalf, sextra))
    ]
    l3 = [
        ('\\True Sau cả hai đợt trả nợ, số dư trong tài khoản là $%s$ tỉ đồng' % sfin,
         'Đúng. Số dư mới là $%s + %s = %s$ (tỉ đồng).' % (s_bah, sextra, sfin)),
        ('Sau cả hai đợt trả nợ, chủ xưởng đã trả hết nợ và còn dư tiền dương',
         'Sai. Số dư vẫn là $%s$ tỉ đồng ($< 0$) nên vẫn còn nợ.' % sfin)
    ]
    l4 = [
        ('\\True Để đưa số dư tài khoản về đúng $0$ tỉ đồng, chủ xưởng cần trả nốt $%s$ tỉ đồng' % sfin[1:],
         'Đúng. Số đối của $%s$ là $%s$, nên cần nộp thêm $%s$ tỉ đồng.' % (sfin, sfin[1:], sfin[1:])),
        ('Tổng số tiền chủ xưởng đã trả sau cả hai đợt là $%s$ tỉ đồng' % _fmt_dec(half_pay - extra_pay),
         'Sai. Tổng đã trả là $%s + %s = %s$ (tỉ đồng).' % (shalf, sextra, _fmt_dec(half_pay + extra_pay)))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
