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

def bt_dang10_p2_b2_c6_ds6(self):
    # Dạng 10: Phân tích điều kiện để phân số viết được thành hỗn số dương và chọn lọc trong danh sách
    # A = (15/8 -> 1 7/8), B = (-9/4 -> am, khong phai hon so duong), C = (5/7 -> < 1), D = (24/6 = 4 -> so nguyen)
    p1, q1, r1 = random.choice([(15, 8, (1, 7, 8)), (23, 5, (4, 3, 5)), (24, 7, (3, 3, 7)), (31, 6, (5, 1, 6))])
    a2, b2 = random.choice([(-9, 4), (-11, 5), (-13, 6)])
    a3, b3 = random.choice([(5, 7), (4, 9), (6, 11)])
    val4 = random.choice([3, 4, 5])
    b4 = random.choice([5, 6, 7])
    a4 = val4 * b4

    noidungcauhoi = ('Cho bốn phân số: $A = \\dfrac{%s}{%s}$; $B = \\dfrac{%s}{%s}$; $C = \\dfrac{%s}{%s}$; $D = \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (p1, q1, a2, b2, a3, b3, a4, b4))

    l1 = [
        ('\\True Phân số $A$ lớn hơn $1$ và viết được dưới dạng hỗn số dương là $%s\\dfrac{%s}{%s}$' % (r1[0], r1[1], r1[2]),
         'Đúng. Vì $%s > %s > 0$ và $%s$ không chia hết cho $%s$, nên $A = %s\\dfrac{%s}{%s}$.' % (p1, q1, p1, q1, r1[0], r1[1], r1[2])),
        ('Phân số $A$ nhỏ hơn $1$ nên không viết được thành hỗn số dương',
         'Sai. Tử số $%s > %s$ nên $A > 1$, viết được thành hỗn số dương $%s\\dfrac{%s}{%s}$.' % (p1, q1, r1[0], r1[1], r1[2]))
    ]
    l2 = [
        ('\\True Phân số $B$ nhỏ hơn $0$ nên không thể viết được dưới dạng một hỗn số dương',
         'Đúng. Mọi hỗn số dương đều lớn hơn $1 > 0$, còn $B = \\dfrac{%s}{%s} < 0$ nên không viết được thành hỗn số dương.' % (a2, b2)),
        ('Phân số $B$ viết được dưới dạng hỗn số dương vì $|%s| > %s$' % (a2, b2),
         'Sai. Phân số viết được thành hỗn số dương phải là phân số dương lớn hơn $1$; $B < 0$ nên không phải.' % ())
    ]
    l3 = [
        ('\\True Phân số $C$ dương nhưng nhỏ hơn $1$ nên không thể viết thành hỗn số dương',
         'Đúng. Vì $0 < %s < %s$ nên $0 < C < 1$, phần nguyên nếu tách sẽ bằng $0$, không tạo thành hỗn số dương.' % (a3, b3)),
        ('Trong bốn phân số đã cho, chỉ có $C$ là phân số nhỏ nhất',
         'Sai. $C > 0$ còn $B < 0$ nên $B$ mới là phân số nhỏ nhất.')
    ]
    l4 = [
        ('\\True Phân số $D$ rút gọn bằng số tự nhiên $%s$ (chia hết, số dư bằng $0$) nên không viết thành hỗn số dương có phần phân số khác $0$' % (val4),
         'Đúng. Ta có $D = \\dfrac{%s}{%s} = %s$ là một số nguyên, khi chia tử cho mẫu có số dư bằng $0$.' % (a4, b4, val4)),
        ('Có đúng $2$ phân số trong bốn phân số trên lớn hơn $1$ và viết được thành hỗn số dương',
         'Sai. Tuy cả $A$ và $D$ đều lớn hơn $1$, nhưng $D = %s$ là số tự nhiên nên chỉ có $1$ phân số là $A$ viết thành hỗn số dương (có phần nguyên và phần phân số).' % (val4))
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
