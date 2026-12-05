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
    if isinstance(val, Decimal):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.10f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, sp.Rational):
        if val.q == 1:
            return str(val.p)
        if val < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.p), val.q)
        return '\\dfrac{%s}{%s}' % (val.p, val.q)
    return str(val)

def fmt_honso(val):
    p, q = val.p, val.q
    if q == 1:
        return str(p)
    sign = '-' if p < 0 else ''
    ap = abs(p)
    whole = ap // q
    rem = ap % q
    if whole == 0:
        return '%s\\dfrac{%s}{%s}' % (sign, rem, q)
    return '%s%s\\dfrac{%s}{%s}' % (sign, whole, rem, q)

def fmt_paren(s):
    if s.startswith('-'):
        return '\\left(%s\\right)' % s
    return s

def bt_dang18_p4_b4_c1_ds7(self):
    # Dạng 18: Bài toán thực tế thương mại, khuyến mãi mua sắm (áp dụng quy tắc chuyển vế)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        gia_goc = random.choice([800, 850, 900, 950]) # đơn vị nghìn đồng
        giam_pt = random.choice([10, 15, 20])
        so_luong = random.choice([2, 3])
        giam_vi = random.choice([30, 40, 45, 50]) # đơn vị nghìn đồng

        gia_sau_pt = sp.Rational(gia_goc * (100 - giam_pt), 100)
        tong_tra = int(so_luong * (gia_sau_pt - giam_vi))

        noidungcauhoi = ('''Một cửa hàng điện máy niêm yết giá một chiếc tai nghe không dây là $%s$ nghìn đồng. Nhân dịp khai trương, cửa hàng giảm giá $%s\\%%$ trên giá niêm yết. Ngoài ra, nếu khách hàng thanh toán qua ví điện tử sẽ được giảm thêm một khoản tiền cố định trên mỗi sản phẩm. Bác Nam mua $%s$ chiếc tai nghe này và thanh toán qua ví điện tử với tổng số tiền phải trả là $%s$ nghìn đồng. Hỏi mỗi chiếc tai nghe được giảm thêm bao nhiêu nghìn đồng khi thanh toán qua ví điện tử?'''
                         % (gia_goc, giam_pt, so_luong, tong_tra))

        loigiai = ('''Giá của một chiếc tai nghe sau khi giảm giá khai trương $%s\\%%$ là:\\\\
$$%s \\cdot \\left(100\\%% - %s\\%%\\right) = %s \\cdot %s = %s \\text{ (nghìn đồng)}.$$\\\\
Gọi $x$ (nghìn đồng) là số tiền mỗi chiếc tai nghe được giảm thêm khi thanh toán qua ví điện tử ($x > 0$).\\\\
Theo đề bài, tổng số tiền bác Nam phải trả cho $%s$ chiếc tai nghe là $%s$ nghìn đồng nên ta có đẳng thức:\\\\
\\begin{aligned}
%s \\cdot (%s - x) &= %s \\\\
%s - x &= %s : %s \\\\
%s - x &= %s \\\\
x &= %s - %s \\\\
x &= %s.
\\end{aligned}\\\\
Vậy mỗi chiếc tai nghe được giảm thêm $%s$ nghìn đồng khi thanh toán qua ví điện tử.'''
                   % (giam_pt, gia_goc, giam_pt, gia_goc, fmt_vn(Decimal(100 - giam_pt) / Decimal(100)), int(gia_sau_pt),
                      so_luong, tong_tra,
                      so_luong, int(gia_sau_pt), tong_tra,
                      int(gia_sau_pt), tong_tra, so_luong,
                      int(gia_sau_pt), tong_tra // so_luong,
                      int(gia_sau_pt), tong_tra // so_luong,
                      giam_vi,
                      giam_vi))

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
