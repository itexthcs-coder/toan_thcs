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

def bt_dang19_p2_b2_c6_ds6(self):
    # Dạng 19: Bài toán thực tế so sánh đơn giá chọn mua hộp bút tiết kiệm hơn
    cfgs = [
        (12, 75, 15, 88, 60, 375, 352),    # 75/12 = 375/60 > 88/15 = 352/60 -> hop 15 re hon
        (10, 64, 12, 75, 60, 384, 375),    # 64/10 = 384/60 > 75/12 = 375/60 -> hop 12 re hon
        (8, 52, 12, 75, 24, 156, 150),     # 52/8 = 156/24 > 75/12 = 150/24 -> hop 12 re hon
        (15, 92, 20, 118, 60, 368, 354)    # 92/15 = 368/60 > 118/20 = 354/60 -> hop 20 re hon
    ]
    n1, p1, n2, p2, mc, u1, u2 = random.choice(cfgs)
    f1 = Fraction(p1, n1)
    f2 = Fraction(p2, n2)
    q1, r1 = divmod(p1, n1)
    # Rút gọn phần phân số của q1 + r1/n1:
    fr_rem1 = Fraction(r1, n1)

    noidungcauhoi = ('Ở một cửa hàng văn phòng phẩm, cùng một loại bút bi được bán theo hai quy cách đóng hộp: Hộp thứ nhất gồm $%s$ chiếc bút có giá $%s$ nghìn đồng; Hộp thứ hai gồm $%s$ chiếc bút có giá $%s$ nghìn đồng. Xét tính đúng, sai của các khẳng định sau:' % (n1, p1, n2, p2))

    l1 = [
        ('\\True Giá tiền mỗi chiếc bút trong Hộp thứ nhất là $\\dfrac{%s}{%s}$ nghìn đồng và trong Hộp thứ hai là $\\dfrac{%s}{%s}$ nghìn đồng' % (p1, n1, p2, n2),
         'Đúng. Chia giá tiền hộp cho số bút trong hộp, đơn giá mỗi chiếc bút ở hai hộp lần lượt là $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ (nghìn đồng).' % (p1, n1, p2, n2)),
        ('Giá tiền mỗi chiếc bút trong Hộp thứ nhất là $\\dfrac{%s}{%s}$ nghìn đồng' % (n1, p1),
         'Sai. Phải lấy số tiền chia cho số bút, tức $\\dfrac{%s}{%s}$ nghìn đồng.' % (p1, n1))
    ]
    l2 = [
        ('\\True Quy đồng mẫu hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ với mẫu chung $%s$ ta được $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (p1, n1, p2, n2, mc, u1, mc, u2, mc),
         'Đúng. $\\text{BCNN}(%s, %s) = %s$, suy ra $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (n1, n2, mc, p1, n1, u1, mc, p2, n2, u2, mc)),
        ('Mẫu số chung nhỏ nhất của hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ là $%s$' % (p1, n1, p2, n2, n1 * n2),
         'Sai. Mẫu chung nhỏ nhất là $\\text{BCNN}(%s, %s) = %s < %s$.' % (n1, n2, mc, n1 * n2))
    ]
    l3 = [
        ('\\True Mua Hộp thứ hai ($%s$ chiếc bút) có giá tính trên mỗi chiếc bút rẻ hơn so với mua Hộp thứ nhất' % (n2),
         'Đúng. Vì $%s > %s$ nên $\\dfrac{%s}{%s} > \\dfrac{%s}{%s}$, tức là giá mỗi chiếc bút ở Hộp thứ hai rẻ hơn.' % (u1, u2, p1, n1, p2, n2)),
        ('Mua Hộp thứ nhất ($%s$ chiếc bút) có giá tính trên mỗi chiếc bút rẻ hơn Hộp thứ hai' % (n1),
         'Sai. $\\dfrac{%s}{%s} > \\dfrac{%s}{%s}$ nên Hộp thứ nhất đắt hơn tính trên mỗi chiếc bút.' % (p1, n1, p2, n2))
    ]
    l4 = [
        ('\\True Viết giá tiền mỗi chiếc bút ở Hộp thứ nhất (trước khi rút gọn phần dư hoặc đã rút gọn) dưới dạng hỗn số dương là $%s\\dfrac{%s}{%s}$ nghìn đồng' % (q1, fr_rem1.numerator, fr_rem1.denominator),
         'Đúng. Ta có $\\dfrac{%s}{%s} = %s + \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$ (nghìn đồng).' % (p1, n1, q1, fr_rem1.numerator, fr_rem1.denominator, q1, fr_rem1.numerator, fr_rem1.denominator)),
        ('Giá tiền mỗi chiếc bút ở Hộp thứ hai nhỏ hơn $5$ nghìn đồng',
         'Sai. Vì $%s > 5 \\cdot %s = %s$ nên $\\dfrac{%s}{%s} > 5$ nghìn đồng.' % (p2, n2, 5 * n2, p2, n2))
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
