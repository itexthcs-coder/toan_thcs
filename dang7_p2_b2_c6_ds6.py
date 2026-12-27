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

def bt_dang7_p2_b2_c6_ds6(self):
    # Dạng 7: Tìm các số nguyên x thỏa mãn a/m < x/M < b/n (quy đồng mẫu bất đẳng thức phân số)
    m = random.choice([3, 4, 5, 7])
    M = 2 * m
    a = random.choice([-4, -3, -2, 1, 2])
    b = a + 2  # Khoang [2a, 2a+4] -> cac so nguyen la 2a+1, 2a+2, 2a+3 (dung 3 so!)
    x_list = [2 * a + 1, 2 * a + 2, 2 * a + 3]
    x_str = ', '.join(str(v) for v in x_list)

    noidungcauhoi = ('Tìm các số nguyên $x$ thỏa mãn điều kiện $\\dfrac{%s}{%s} < \\dfrac{x}{%s} < \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a, m, M, b, m))

    l1 = [
        ('\\True Khi quy đồng ba phân số về cùng mẫu chung $%s$, ta được $\\dfrac{%s}{%s} < \\dfrac{x}{%s} < \\dfrac{%s}{%s}$' % (M, 2 * a, M, M, 2 * b, M),
         'Đúng. Nhân tử và mẫu của hai phân số ngoài cùng với $2$ được $\\dfrac{%s}{%s} < \\dfrac{x}{%s} < \\dfrac{%s}{%s}$.' % (2 * a, M, M, 2 * b, M)),
        ('Từ đề bài, có thể suy ra ngay $%s < x < %s$ mà không cần quy đồng' % (a, b),
         'Sai. Ba phân số chưa có cùng mẫu số ($%s \\neq %s$) nên phải quy đồng về cùng mẫu $%s$ trước khi so sánh các tử.' % (m, M, M))
    ]
    l2 = [
        ('\\True Có tất cả $3$ số nguyên $x$ thỏa mãn điều kiện trên là $%s$' % (x_str),
         'Đúng. Từ $%s < x < %s$ và $x \\in \\mathbb{Z}$ ta có $x \\in \\{%s\\}$, gồm $3$ giá trị.' % (2 * a, 2 * b, x_str)),
        ('Có tất cả $5$ số nguyên $x$ thỏa mãn vì tính cả hai đầu $%s$ và $%s$' % (2 * a, 2 * b),
         'Sai. Bất đẳng thức là dấu nhỏ hơn hẳn ($<$) nên không lấy hai đầu mút $%s$ và $%s$; chỉ có $3$ số nguyên $x$.' % (2 * a, 2 * b))
    ]
    mid_x = x_list[1]
    l3 = [
        ('\\True Phân số $\\dfrac{%s}{%s}$ ứng với $x = %s$ rút gọn được thành $\\dfrac{%s}{%s}$' % (mid_x, M, mid_x, a + 1, m),
         'Đúng. Với $x = %s = 2 \\cdot (%s)$, ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (chia cả tử và mẫu cho $2$).' % (mid_x, a + 1, mid_x, M, a + 1, m)),
        ('Không có giá trị nguyên nào của $x$ để phân số $\\dfrac{x}{%s}$ rút gọn được thành mẫu $%s$' % (M, m),
         'Sai. Giá trị chẵn $x = %s$ cho phân số $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (mid_x, mid_x, M, a + 1, m))
    ]
    sum_x = sum(x_list)
    l4 = [
        ('\\True Tổng tất cả các số nguyên $x$ thỏa mãn điều kiện trên bằng $%s$' % (sum_x),
         'Đúng. Tổng các giá trị tìm được là: $(%s) + (%s) + (%s) = %s$.' % (x_list[0], x_list[1], x_list[2], sum_x)),
        ('Giá trị nguyên lớn nhất của $x$ thỏa mãn điều kiện trên là $x = %s$' % (2 * b),
         'Sai. Vì $x < %s$ nên giá trị nguyên lớn nhất của $x$ là $%s$.' % (2 * b, x_list[-1]))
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
