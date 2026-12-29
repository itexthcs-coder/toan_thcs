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

def bt_dang16_p2_b2_c7_ds6(self):
    # Dạng 16 (Thực tế): Tàu thăm dò đáy biển lặn xuống và nổi lên (mở rộng bài mở đầu & VD4 trang 34, TikZ cố định tọa độ)
    h0 = -Fraction(random.choice([21, 32, 35]), 100) # -0,32 km
    rate = Fraction(random.choice([18, 21, 25]), 1000) # km/min
    t = random.choice([8, 10])
    dive_dist = rate * t
    h1 = h0 - dive_dist
    up_dist = Fraction(random.choice([11, 12, 15]), 100)
    h2 = h1 + up_dist

    sh0, srate, sdive, sh1, sup, sh2 = (
        _fmt_dec(h0), _fmt_dec(rate), _fmt_dec(dive_dist),
        _fmt_dec(h1), _fmt_dec(up_dist), _fmt_dec(h2)
    )

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,3.2);\n'
        '\\draw[line width=1pt, dashed] (0,2.5) -- (4.4,2.5);\n'
        '\\draw[line width=1pt] (-0.15,2.5) -- (0.15,2.5);\n'
        '\\node[left=4pt] at (-0.15,2.5) {$0\\text{ km}$};\n'
        '\\fill (1.8,1.8) circle (1.5pt) node[right=4pt] {Ban đầu: $%s\\text{ km}$};\n'
        '\\fill (1.8,1.1) circle (1.5pt) node[right=4pt] {Sau khi nổi: $B$};\n'
        '\\fill (1.8,0.4) circle (1.5pt) node[right=4pt] {Sau %s phút lặn: $A$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sh0, t)

    noidungcauhoi = ('Một tàu thăm dò đáy biển đang ở độ cao $%s\\text{ km}$ so với mực nước biển. Tàu bắt đầu lặn xuống đều với tốc độ $%s\\text{ km/phút}$ trong $%s$ phút tới vị trí $A$, sau đó nổi lên thêm $%s\\text{ km}$ tới vị trí $B$. Xét tính đúng, sai của các khẳng định sau:\n%s' % (
        sh0, srate, t, sup, tikz
    ))
    l1 = [
        ('\\True Sau $%s$ phút lặn, tàu đã đi xuống thêm được $%s\\text{ km}$' % (t, sdive),
         'Đúng. Quãng đường tàu lặn thêm là $%s \\cdot %s = %s\\text{ (km)}$.' % (srate, t, sdive)),
        ('Sau $%s$ phút lặn, tàu đi xuống thêm được $%s\\text{ km}$' % (t, _fmt_dec(rate * 100 if t == 10 else rate * 100)),
         'Sai. Quãng đường lặn thêm là $%s \\cdot %s = %s\\text{ (km)}$.' % (srate, t, sdive))
    ]
    l2 = [
        ('\\True Độ cao của tàu tại vị trí $A$ so với mực nước biển là $%s\\text{ km}$' % sh1,
         'Đúng. Độ cao tại $A$ là $%s - %s = %s\\text{ (km)}$.' % (sh0, sdive, sh1)),
        ('Độ cao của tàu tại vị trí $A$ so với mực nước biển là $%s\\text{ km}$' % _fmt_dec(h0 + dive_dist),
         'Sai. Lặn xuống sâu hơn phải trừ đi $%s$, nên độ cao tại $A$ là $%s\\text{ km}$.' % (sdive, sh1))
    ]
    l3 = [
        ('\\True Độ cao của tàu tại vị trí $B$ sau khi nổi lên thêm là $%s\\text{ km}$' % sh2,
         'Đúng. Độ cao tại $B$ là $%s + %s = %s\\text{ (km)}$.' % (sh1, sup, sh2)),
        ('Tại vị trí $B$, tàu đã nổi hẳn lên trên mặt nước biển',
         'Sai. Độ cao tại $B$ là $%s\\text{ km} < 0$ nên tàu vẫn ở dưới mặt biển.' % sh2)
    ]
    l4 = [
        ('\\True Vị trí $B$ ở cao hơn vị trí $A$ nhưng vẫn thấp hơn vị trí ban đầu của tàu',
         'Đúng. Vì $%s < %s < %s < 0$.' % (sh1, sh2, sh0)),
        ('Khoảng cách giữa vị trí $A$ và mực nước biển nhỏ hơn khoảng cách giữa vị trí ban đầu và mực nước biển',
         'Sai. $A$ sâu $%s\\text{ km}$ còn ban đầu sâu $%s\\text{ km}$.' % (sh1[1:], sh0[1:]))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
