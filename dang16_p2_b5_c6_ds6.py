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


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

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

def bt_dang16_p2_b5_c6_ds6(self):
    # Dạng 16 (Ứng dụng): Siêu thị khuyến mại Black Friday và giảm giá sản phẩm
    n1 = random.choice([4, 5, 6, 8])
    m1 = random.choice([i for i in range(2, n1) if math.gcd(i, n1) == 1])
    total_items = n1 * random.choice([500, 800, 1000, 1200])
    disc_items = (total_items // n1) * m1

    n2 = random.choice([4, 5, 8, 10])
    m2 = random.choice([i for i in range(1, n2) if math.gcd(i, n2) == 1])
    price = n2 * random.choice([40, 50, 60, 80])
    disc_amt = (price // n2) * m2
    new_price = price - disc_amt

    noidungcauhoi = ('Trong ngày hội khuyến mại, có $\\dfrac{%s}{%s}$ số mặt hàng trong một siêu thị được giảm giá, tương ứng với $%s$ mặt hàng. Trong đó, một chiếc áo có giá niêm yết $%s$ nghìn đồng được giảm $\\dfrac{%s}{%s}$ giá bán. Xét tính đúng, sai của các khẳng định sau:' % (
        m1, n1, disc_items, price, m2, n2
    ))

    l1 = [
        ('\\True Tổng số mặt hàng của siêu thị là $%s$ mặt hàng' % total_items,
         'Đúng. Tổng số mặt hàng của siêu thị là $%s : \\dfrac{%s}{%s} = %s$.' % (disc_items, m1, n1, total_items)),
        ('Tổng số mặt hàng của siêu thị là $%s$ mặt hàng' % ((disc_items * m1) // n1),
         'Sai. Tìm tổng số mặt hàng theo Bài toán 2: $%s : \\dfrac{%s}{%s} = %s$.' % (disc_items, m1, n1, total_items))
    ]
    l2 = [
        ('\\True Số mặt hàng không được giảm giá trong ngày hội là $%s$ mặt hàng' % (total_items - disc_items),
         'Đúng. Số mặt hàng không giảm giá là $%s - %s = %s$.' % (total_items, disc_items, total_items - disc_items)),
        ('Số mặt hàng không được giảm giá nhiều hơn số mặt hàng được giảm giá' if (total_items - disc_items) < disc_items else 'Số mặt hàng không giảm giá chiếm một nửa siêu thị',
         'Sai. Số mặt hàng không giảm giá là $%s$, chiếm $\\dfrac{%s}{%s}$ tổng số mặt hàng.' % (total_items - disc_items, n1 - m1, n1))
    ]
    l3 = [
        ('\\True Số tiền được giảm của chiếc áo là $%s$ nghìn đồng' % disc_amt,
         'Đúng. Số tiền được giảm là $%s \\cdot \\dfrac{%s}{%s} = %s$ (nghìn đồng).' % (price, m2, n2, disc_amt)),
        ('Số tiền được giảm của chiếc áo là $%s$ nghìn đồng' % (price - disc_amt),
         'Sai. $%s$ nghìn đồng là giá sau khi giảm, còn số tiền được giảm là $%s$ nghìn đồng.' % (new_price, disc_amt))
    ]
    l4 = [
        ('\\True Giá bán của chiếc áo sau khi giảm giá là $%s$ nghìn đồng' % new_price,
         'Đúng. Giá bán mới là $%s - %s = %s$ (nghìn đồng).' % (price, disc_amt, new_price)),
        ('Giá bán của chiếc áo sau khi giảm giá bằng $\\dfrac{%s}{%s}$ giá niêm yết' % (m2, n2),
         'Sai. Giá sau giảm chiếm $1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ giá niêm yết.' % (m2, n2, n2 - m2, n2))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
