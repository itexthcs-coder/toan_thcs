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

def bt_dang3_p2_b1_c6_ds6(self):
    # Dạng 3: Phân tích phân số tối giản, ước chung và kết quả rút gọn
    irr1 = random.choice([(-7, 15), (-5, 12), (11, 23), (-9, 14), (7, 19)])
    base_red = random.choice([(-3, 5, 4), (-2, 3, 5), (3, 4, 6), (-4, 5, 3)])
    p, q, k = base_red
    red_a, red_b = p * k, q * k

    c_pair = random.choice([(-4, -9), (-5, -7), (-3, -11)])
    # c_pair la phan so ca tu va mau am nhung toi gian (sau khi doi dau thanh duong/duong)
    d_pair = random.choice([(12, -18, 6), (-15, 25, 5), (14, -21, 7)])
    dp, dq, dk = d_pair
    d_simp_n = (-dp // dk)
    d_simp_d = (abs(dq) // dk)

    noidungcauhoi = ('Cho bốn phân số sau: $A = \\dfrac{%s}{%s}$; $B = \\dfrac{%s}{%s}$; $C = \\dfrac{%s}{%s}$; $D = \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (irr1[0], irr1[1], red_a, red_b, c_pair[0], c_pair[1], dp, dq))

    l1 = [
        ('\\True Phân số $A$ là phân số tối giản vì tử số và mẫu số chỉ có ước chung là $1$ và $-1$',
         'Đúng. Hai số $%s$ và $%s$ có ước chung lớn nhất bằng $1$, chỉ có ước chung là $1$ và $-1$ nên $A$ là phân số tối giản.' % (irr1[0], irr1[1])),
        ('Phân số $A$ chưa phải là phân số tối giản vì tử số là số âm',
         'Sai. Tính tối giản phụ thuộc vào việc tử và mẫu có ước chung khác $\\pm 1$ hay không, không phụ thuộc vào dấu âm.')
    ]
    l2 = [
        ('\\True Rút gọn phân số $B$ đến tối giản ta được phân số $\\dfrac{%s}{%s}$' % (p, q),
         'Đúng. Chia cả tử và mẫu của $B = \\dfrac{%s}{%s}$ cho ước chung lớn nhất là $%s$, ta được $\\dfrac{%s}{%s}$.' % (red_a, red_b, k, p, q)),
        ('Phân số $B$ khi rút gọn đến tối giản bằng $\\dfrac{%s}{%s}$' % (-p, q),
         'Sai. Khi chia cả tử và mẫu của $\\dfrac{%s}{%s}$ cho $%s$, dấu của tử số giữ nguyên nên kết quả đúng phải là $\\dfrac{%s}{%s}$.' % (red_a, red_b, k, p, q))
    ]
    l3 = [
        ('\\True Phân số $C$ có thể viết thành phân số bằng nó với mẫu dương là $\\dfrac{%s}{%s}$ và đây là phân số tối giản' % (-c_pair[0], -c_pair[1]),
         'Đúng. Nhân cả tử và mẫu của $C = \\dfrac{%s}{%s}$ với $-1$ được $\\dfrac{%s}{%s}$, tử và mẫu chỉ có ước chung là $\\pm 1$ nên $C$ cũng là phân số tối giản.' % (c_pair[0], c_pair[1], -c_pair[0], -c_pair[1])),
        ('Phân số $C$ bằng phân số $\\dfrac{%s}{%s}$' % (c_pair[0], -c_pair[1]),
         'Sai. Vì cả tử và mẫu đều âm nên khi nhân với $-1$ ta được phân số dương $\\dfrac{%s}{%s}$, không phải số âm.' % (-c_pair[0], -c_pair[1]))
    ]
    l4 = [
        ('\\True Phân số $D$ khi viết dưới dạng phân số tối giản có mẫu dương thì tổng tử số và mẫu số bằng $%s$' % (d_simp_n + d_simp_d),
         'Đúng. Ta rút gọn $D = \\dfrac{%s}{%s}$ bằng cách chia cả tử và mẫu cho $-%s$ (nếu $D$ có mẫu âm) hoặc chia cho $%s$ rồi nhân $-1$, được $\\dfrac{%s}{%s}$. Tổng tử và mẫu là $(%s) + %s = %s$.' % (dp, dq, dk, dk, d_simp_n, d_simp_d, d_simp_n, d_simp_d, d_simp_n + d_simp_d)),
        ('Phân số $D$ không thể rút gọn được nữa vì một số dương và một số âm không có ước chung dương lớn hơn $1$',
         'Sai. Cả $%s$ và $%s$ đều chia hết cho ước chung $%s > 1$ nên $D$ rút gọn được thành $\\dfrac{%s}{%s}$.' % (dp, dq, dk, d_simp_n, d_simp_d))
    ]

    # Fix wording in l4 solution if dp < 0 and dq > 0
    if dq > 0:
        d_simp_n = dp // dk
        d_simp_d = dq // dk
        l4 = [
            ('\\True Phân số $D$ khi viết dưới dạng phân số tối giản có mẫu dương thì tổng tử số và mẫu số bằng $%s$' % (d_simp_n + d_simp_d),
             'Đúng. Chia cả tử và mẫu của $D = \\dfrac{%s}{%s}$ cho $%s$ ta được phân số tối giản có mẫu dương là $\\dfrac{%s}{%s}$, có tổng tử số và mẫu số là $(%s) + %s = %s$.' % (dp, dq, dk, d_simp_n, d_simp_d, d_simp_n, d_simp_d, d_simp_n + d_simp_d)),
            ('Phân số $D$ không thể rút gọn được nữa vì tử số là số âm',
             'Sai. Cả $%s$ và $%s$ đều chia hết cho $%s > 1$ nên $D$ rút gọn được thành $\\dfrac{%s}{%s}$.' % (dp, dq, dk, d_simp_n, d_simp_d))
        ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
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
    return content
