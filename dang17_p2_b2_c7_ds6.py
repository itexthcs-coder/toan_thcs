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

def bt_dang17_p2_b2_c7_ds6(self):
    # Dạng 17 (Thực tế): Chênh lệch nhiệt độ và tăng nhiệt độ tủ bảo quản (mở rộng Vận dụng 1 & Bài 7.9, 7.10)
    t_freeze = -Fraction(3883, 100) # -38,83
    t_boil = Fraction(35673, 100)   # 356,73
    t_cur = -Fraction(random.choice([454, 512, 548]), 10)
    dt_melt = t_freeze - t_cur      # delta to melt
    dt_boil = t_boil - t_cur        # delta to boil

    st_f, st_b, st_c = _fmt_dec(t_freeze), _fmt_dec(t_boil), _fmt_dec(t_cur)
    sdt_m, sdt_b = _fmt_dec(dt_melt), _fmt_dec(dt_boil)

    noidungcauhoi = ('Biết điểm đông đặc và điểm sôi của thủy ngân lần lượt là $%s^\\circ\\text{C}$ và $%s^\\circ\\text{C}$. Một lượng thủy ngân đang được bảo quản trong tủ lạnh ở nhiệt độ $%s^\\circ\\text{C}$. Xét tính đúng, sai của các khẳng định sau:' % (
        st_f, st_b, st_c
    ))
    l1 = [
        ('\\True Tại nhiệt độ $%s^\\circ\\text{C}$, lượng thủy ngân trên đang ở thể rắn' % st_c,
         'Đúng. Vì $%s < %s$ nên nhiệt độ tủ thấp hơn điểm đông đặc, thủy ngân ở thể rắn.' % (st_c, st_f)),
        ('Tại nhiệt độ $%s^\\circ\\text{C}$, lượng thủy ngân trên đang ở thể lỏng' % st_c,
         'Sai. $%s$ thấp hơn điểm đông đặc $%s$ nên thủy ngân đã đông đặc thành thể rắn.' % (st_c, st_f))
    ]
    l2 = [
        ('\\True Nhiệt độ của tủ cần tăng thêm $%s^\\circ\\text{C}$ để đạt tới điểm đông đặc $%s^\\circ\\text{C}$' % (sdt_m, st_f),
         'Đúng. Độ chênh lệch là $%s - (%s) = %s^\\circ\\text{C}$.' % (st_f, st_c, sdt_m)),
        ('Nhiệt độ của tủ cần tăng thêm $%s^\\circ\\text{C}$ để đạt tới điểm đông đặc' % _fmt_dec(-t_cur - t_freeze),
         'Sai. Tính đúng: $%s - (%s) = %s^\\circ\\text{C}$.' % (st_f, st_c, sdt_m))
    ]
    l3 = [
        ('\\True Để thủy ngân bắt đầu bay hơi (sôi), nhiệt độ của tủ phải tăng thêm $%s^\\circ\\text{C}$' % sdt_b,
         'Đúng. Độ tăng cần thiết là $%s - (%s) = %s + %s = %s^\\circ\\text{C}$.' % (st_b, st_c, st_b, st_c[1:], sdt_b)),
        ('Để thủy ngân bắt đầu bay hơi, nhiệt độ của tủ phải tăng thêm $%s^\\circ\\text{C}$' % _fmt_dec(t_boil + t_cur),
         'Sai. Phải lấy $%s - (%s) = %s^\\circ\\text{C}$.' % (st_b, st_c, sdt_b))
    ]
    l4 = [
        ('\\True Khoảng cách nhiệt độ giữa điểm sôi và điểm đông đặc của thủy ngân là $%s^\\circ\\text{C}$' % _fmt_dec(t_boil - t_freeze),
         'Đúng. $%s - (%s) = %s^\\circ\\text{C}$.' % (st_b, st_f, _fmt_dec(t_boil - t_freeze))),
        ('Nhiệt độ tủ bảo quản thấp hơn $0^\\circ\\text{C}$ một khoảng nhỏ hơn điểm đông đặc của thủy ngân',
         'Sai. $%s$ cách $0$ là $%s^\\circ\\text{C}$, lớn hơn $%s^\\circ\\text{C}$.' % (st_c, st_c[1:], st_f[1:]))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
