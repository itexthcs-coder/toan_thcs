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

def bt_dang15_p2_b1_c6_ds6(self):
    # Dạng 15: Liệt kê các phân số bằng phân số tối giản p/q có mẫu dương nhỏ hơn M
    pairs = [(-2, 3), (-3, 4), (-2, 5), (-3, 5), (2, 5), (3, 4)]
    p, q = random.choice(pairs)
    k_max = random.choice([3, 4, 5])
    M = q * k_max + random.choice([1, 2])
    # Mau duong < M gom: q*1, q*2, ..., q*k_max -> co dung k_max phan so!
    ps_list = ['\\dfrac{%s}{%s}' % (p * i, q * i) for i in range(1, k_max + 1)]
    ps_list_str = ', '.join(ps_list)
    k_ref = random.choice([2, 3])
    a_ref, b_ref = p * k_ref, q * k_ref

    noidungcauhoi = ('Xét tập hợp tất cả các phân số bằng phân số $\\dfrac{%s}{%s}$ sao cho mẫu số là số nguyên dương nhỏ hơn $%s$. Xét tính đúng, sai của các khẳng định sau:' % (a_ref, b_ref, M))

    l1 = [
        ('\\True Phân số tối giản có mẫu dương bằng $\\dfrac{%s}{%s}$ là $\\dfrac{%s}{%s}$' % (a_ref, b_ref, p, q),
         'Đúng. Chia cả tử và mẫu của $\\dfrac{%s}{%s}$ cho $%s$ ta được phân số tối giản là $\\dfrac{%s}{%s}$.' % (a_ref, b_ref, k_ref, p, q)),
        ('Phân số $\\dfrac{%s}{%s}$ là phân số có mẫu dương nhỏ nhất bằng $\\dfrac{%s}{%s}$' % (a_ref, b_ref, a_ref, b_ref),
         'Sai. Phân số có mẫu dương nhỏ nhất bằng $\\dfrac{%s}{%s}$ là dạng tối giản $\\dfrac{%s}{%s}$ (mẫu là $%s < %s$).' % (a_ref, b_ref, p, q, q, b_ref))
    ]
    l2 = [
        ('\\True Các mẫu số thỏa mãn điều kiện bài toán đều phải là bội dương của $%s$ và nhỏ hơn $%s$' % (q, M),
         'Đúng. Mọi phân số bằng phân số tối giản $\\dfrac{%s}{%s}$ có dạng $\\dfrac{%s \\cdot k}{%s \\cdot k}$ ($k \\in \\mathbb{Z}, k \\neq 0$). Để mẫu số dương nhỏ hơn $%s$, $k$ phải là số nguyên dương sao cho $%s \\cdot k < %s$.' % (p, q, p, q, M, q, M)),
        ('Mẫu số có thể nhận mọi số tự nhiên từ $1$ đến $%s$' % (M - 1),
         'Sai. Tử số phải là số nguyên nên mẫu số bắt buộc phải chia hết cho $%s$ (là bội của $%s$).' % (q, q))
    ]
    l3 = [
        ('\\True Có đúng $%s$ phân số thỏa mãn điều kiện đề bài, đó là: $%s$' % (k_max, ps_list_str),
         'Đúng. Lần lượt nhân cả tử và mẫu của $\\dfrac{%s}{%s}$ với $k = 1, 2, \\dots, %s$, ta được $%s$ phân số có mẫu dương nhỏ hơn $%s$ là: $%s$.' % (p, q, k_max, k_max, M, ps_list_str)),
        ('Chỉ có $%s$ phân số thỏa mãn điều kiện đề bài' % (k_max - 1),
         'Sai. Ngoài $%s$ phân số đầu, phân số ứng với $k = %s$ là $\\dfrac{%s}{%s}$ vẫn có mẫu $%s < %s$, nên có tất cả $%s$ phân số.' % (k_max - 1, k_max, p * k_max, q * k_max, q * k_max, M, k_max))
    ]
    sum_num = sum(p * i for i in range(1, k_max + 1))
    l4 = [
        ('\\True Tổng tất cả các tử số của những phân số tìm được bằng $%s$' % (sum_num),
         'Đúng. Các tử số lần lượt là $%s$, tổng bằng $%s$.' % (', '.join(str(p * i) for i in range(1, k_max + 1)), sum_num)),
        ('Tổng tất cả các tử số của những phân số tìm được bằng $%s$' % (sum_num + p),
         'Sai. Cộng các tử số của $%s$ phân số tìm được ta được kết quả là $%s$.' % (k_max, sum_num))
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
