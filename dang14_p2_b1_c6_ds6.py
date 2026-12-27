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

def bt_dang14_p2_b1_c6_ds6(self):
    # Dạng 14: Tìm phân số bằng phân số tối giản p/q khi biết tổng (hoặc hiệu) của tử và mẫu
    pairs = [(2, 5), (3, 5), (3, 7), (4, 7), (2, 7), (3, 4)]
    p, q = random.choice(pairs)
    k = random.choice([3, 4, 5, 6])
    a = p * k
    b = q * k
    tong = a + b
    hieu = b - a

    noidungcauhoi = ('Tìm một phân số $\\dfrac{a}{b}$ ($a, b \\in \\mathbb{N}^*$), biết $\\dfrac{a}{b} = \\dfrac{%s}{%s}$ và tổng của tử số và mẫu số bằng $%s$. Xét tính đúng, sai của các khẳng định sau:' % (p, q, tong))

    l1 = [
        ('\\True Phân số $\\dfrac{a}{b}$ có thể viết dưới dạng $\\dfrac{%s \\cdot k}{%s \\cdot k}$ với $k$ là số nguyên dương khác $0$' % (p, q),
         'Đúng. Vì $\\dfrac{%s}{%s}$ là phân số tối giản và $\\dfrac{a}{b} = \\dfrac{%s}{%s}$ nên $a = %s \\cdot k$ và $b = %s \\cdot k$ ($k \\in \\mathbb{N}^*$).' % (p, q, p, q, p, q)),
        ('Phải có $a = %s$ và $b = %s$ mới thỏa mãn $\\dfrac{a}{b} = \\dfrac{%s}{%s}$' % (p, q, p, q),
         'Sai. Nếu $a = %s, b = %s$ thì $a + b = %s \\neq %s$. Do đó phải nhân cả tử và mẫu với cùng một số $k > 1$.' % (p, q, p + q, tong))
    ]
    l2 = [
        ('\\True Giá trị số nhân thêm là $k = %s$' % (k),
         'Đúng. Ta có $a + b = %sk + %sk = %sk = %s \\Rightarrow k = \\dfrac{%s}{%s} = %s$.' % (p, q, p + q, tong, tong, p + q, k)),
        ('Giá trị số nhân thêm là $k = %s$' % (k + 1),
         'Sai. Tổng $a + b = (%s + %s) \\cdot k = %s \\cdot k = %s$, suy ra $k = %s$.' % (p, q, p + q, tong, k))
    ]
    l3 = [
        ('\\True Phân số cần tìm là $\\dfrac{%s}{%s}$' % (a, b),
         'Đúng. Với $k = %s$, ta được $a = %s \\cdot %s = %s$ và $b = %s \\cdot %s = %s$, tức phân số $\\dfrac{%s}{%s}$.' % (k, p, k, a, q, k, b, a, b)),
        ('Phân số cần tìm là $\\dfrac{%s}{%s}$' % (b, a),
         'Sai. Phân số $\\dfrac{%s}{%s}$ không bằng $\\dfrac{%s}{%s}$ vì $%s < %s$ nên tử phải nhỏ hơn mẫu.' % (b, a, p, q, p, q))
    ]
    l4 = [
        ('\\True Hiệu giữa mẫu số và tử số của phân số tìm được là $b - a = %s$' % (hieu),
         'Đúng. Ta có $b - a = %s - %s = %s$.' % (b, a, hieu)),
        ('Nếu lấy $a$ chia hết cho $b$ thì thương nhận được là một số nguyên',
         'Sai. Vì $0 < %s < %s$ nên $\\dfrac{%s}{%s}$ không phải là số nguyên.' % (a, b, a, b))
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
