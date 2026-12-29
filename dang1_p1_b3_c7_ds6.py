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

def _fmt_dec(d):
    s = format(d, 'f')
    if '.' in s:
        ip, fp = s.split('.')
        fp = fp.rstrip('0')
        if not fp:
            s = ip
        else:
            s = ip + '.' + fp
    if s == '-0':
        s = '0'
    neg = s.startswith('-')
    body = s[1:] if neg else s
    if '.' in body:
        ip, fp = body.split('.')
    else:
        ip, fp = body, ''
    if len(ip) >= 4:
        ip = '{:,}'.format(int(ip)).replace(',', '\\,')
    res = ('-' if neg else '') + ip + (',' + fp if fp else '')
    return res

def _fmt_dec_keep_zero(d, places):
    # Format Decimal keeping exact decimal places (e.g. 24,0)
    q = Decimal('1') if places == 0 else Decimal('0.' + '0' * (places - 1) + '1')
    neg = d < 0
    r = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if r == 0:
        neg = False
    s = format(r, 'f')
    if '.' in s:
        ip, fp = s.split('.')
    else:
        ip, fp = s, ''
    if len(ip) >= 4:
        ip = '{:,}'.format(int(ip)).replace(',', '\\,')
    return ('-' if neg else '') + ip + (',' + fp if fp else '')

def _round_dec_half_up(d, q_str):
    q = Decimal(q_str)
    neg = d < 0
    r = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if r == 0:
        return Decimal('0')
    return -r if neg else r

def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang1_p1_b3_c7_ds6(self):
    # Dạng 1: Nhận biết quy tắc làm tròn số thập phân dương đến một hàng cho trước
    mode = random.choice(['ge5', 'lt5', 'int_tail', 'dec_tail'])
    if mode == 'ge5':
        noidungcauhoi = ('Khi làm tròn một số thập phân dương đến một hàng cho trước, nếu chữ số ngay bên phải hàng làm tròn lớn hơn hoặc bằng $5$ thì ta xử lý chữ số hàng làm tròn như thế nào?')
        da = 'Tăng thêm $1$ đơn vị'
        ds = ['Giữ nguyên không đổi', 'Giảm đi $1$ đơn vị', 'Thay bởi chữ số $0$']
        loigiai = ('Theo quy tắc làm tròn số thập phân dương: nếu chữ số ngay bên phải hàng làm tròn lớn hơn hoặc bằng $5$ thì ta tăng chữ số hàng làm tròn thêm $1$ đơn vị.')
    elif mode == 'lt5':
        noidungcauhoi = ('Khi làm tròn một số thập phân dương đến một hàng cho trước, nếu chữ số ngay bên phải hàng làm tròn nhỏ hơn $5$ thì ta làm gì với chữ số hàng làm tròn?')
        da = 'Giữ nguyên chữ số ở hàng làm tròn'
        ds = ['Tăng chữ số hàng làm tròn thêm $1$ đơn vị', 'Thay chữ số hàng làm tròn bằng chữ số $5$', 'Giảm chữ số hàng làm tròn đi $1$ đơn vị']
        loigiai = ('Theo quy tắc làm tròn số thập phân dương: nếu chữ số ngay bên phải nhỏ hơn $5$ thì ta giữ nguyên chữ số hàng làm tròn.')
    elif mode == 'int_tail':
        noidungcauhoi = ('Khi làm tròn một số thập phân dương đến một hàng ở phần số nguyên (như hàng chục, hàng trăm), đối với các chữ số sau hàng làm tròn ở phần số nguyên ta phải làm gì?')
        da = 'Thay bởi các chữ số $0$'
        ds = ['Bỏ hẳn các chữ số đó đi', 'Giữ nguyên tất cả các chữ số đó', 'Thay bởi các chữ số $9$']
        loigiai = ('Đối với các chữ số sau hàng làm tròn: bỏ đi nếu ở phần thập phân, thay bởi các chữ số $0$ nếu ở phần số nguyên.')
    else:
        noidungcauhoi = ('Khi làm tròn một số thập phân dương đến một hàng ở phần thập phân (như hàng phần mười, phần trăm), các chữ số ở phần thập phân đứng sau hàng làm tròn được xử lý như thế nào?')
        da = 'Bỏ đi tất cả các chữ số đó'
        ds = ['Thay bởi các chữ số $0$', 'Cộng tất cả lại vào hàng làm tròn', 'Giữ nguyên không thay đổi']
        loigiai = ('Theo quy tắc làm tròn: đối với các chữ số sau hàng làm tròn ở phần thập phân, ta bỏ đi.')
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
