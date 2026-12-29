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

def bt_dang18_p2_b2_c7_ds6(self):
    # Dạng 18 (Thực tế): Mức tiêu thụ nhiên liệu xe máy và chi phí xăng (mở rộng Vận dụng 2 trang 32)
    rate100 = Fraction(random.choice([16, 18, 22]), 10) # lit / 100km
    price = random.choice([18500, 21400, 22500])
    dist = random.choice([150, 200, 250])
    lit_100 = rate100
    cost_100 = int(lit_100 * price)
    lit_dist = rate100 * Fraction(dist, 100)
    cost_dist = int(lit_dist * price)

    s_rate, s_ld = _fmt_dec(rate100), _fmt_dec(lit_dist)

    noidungcauhoi = ('Mức tiêu thụ nhiên liệu của một chiếc xe máy là $%s$ lít xăng cho mỗi $100\\text{ km}$. Biết giá một lít xăng là $%s$ đồng. Xét tính đúng, sai của các khẳng định sau:' % (
        s_rate, '{:,}'.format(price).replace(',', '\\,')
    ))
    l1 = [
        ('\\True Đi hết quãng đường $100\\text{ km}$, chiếc xe máy đó tiêu thụ hết số tiền xăng là $%s$ đồng' % '{:,}'.format(cost_100).replace(',', '\\,'),
         'Đúng. Số tiền xăng là $%s \\cdot %s = %s$ (đồng).' % (s_rate, '{:,}'.format(price).replace(',', '\\,'), '{:,}'.format(cost_100).replace(',', '\\,'))),
        ('Đi hết $100\\text{ km}$, tiền xăng là $%s$ đồng' % '{:,}'.format(int(rate100 * 10 * price)).replace(',', '\\,'),
         'Sai. Tiền xăng là $%s \\cdot %s = %s$ (đồng).' % (s_rate, '{:,}'.format(price).replace(',', '\\,'), '{:,}'.format(cost_100).replace(',', '\\,')))
    ]
    l2 = [
        ('\\True Để đi quãng đường $%s\\text{ km}$, lượng xăng cần dùng là $%s$ lít' % (dist, s_ld),
         'Đúng. Lượng xăng cần dùng là $%s \\cdot (%s : 100) = %s$ (lít).' % (s_rate, dist, s_ld)),
        ('Để đi quãng đường $%s\\text{ km}$, lượng xăng cần dùng là $%s$ lít' % (dist, _fmt_dec(lit_dist * 10)),
         'Sai. Lượng xăng là $%s \\cdot %s = %s$ (lít).' % (s_rate, _fmt_dec(Fraction(dist, 100)), s_ld))
    ]
    l3 = [
        ('\\True Tổng tiền xăng cho chuyến đi dài $%s\\text{ km}$ bằng $%s$ đồng' % (dist, '{:,}'.format(cost_dist).replace(',', '\\,')),
         'Đúng. $%s \\cdot %s = %s$ (đồng).' % (s_ld, '{:,}'.format(price).replace(',', '\\,'), '{:,}'.format(cost_dist).replace(',', '\\,'))),
        ('Tổng tiền xăng cho chuyến đi $%s\\text{ km}$ ít hơn $%s$ đồng' % (dist, '{:,}'.format(cost_100).replace(',', '\\,')),
         'Sai. $%s > 100$ nên tiền xăng $%s$ đồng nhiều hơn $%s$ đồng.' % (dist, '{:,}'.format(cost_dist).replace(',', '\\,'), '{:,}'.format(cost_100).replace(',', '\\,')))
    ]
    l4 = [
        ('\\True Trung bình mỗi ki-lô-mét, xe tiêu thụ hết $%s$ lít xăng' % _fmt_dec(rate100 / 100),
         'Đúng. $%s : 100 = %s$ (lít/km).' % (s_rate, _fmt_dec(rate100 / 100))),
        ('Trung bình mỗi ki-lô-mét, xe tiêu thụ hết $%s$ lít xăng' % _fmt_dec(rate100 / 10),
         'Sai. Phải chia cho $100$ nên bằng $%s$ lít/km.' % _fmt_dec(rate100 / 100))
    ]
    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
