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

def bt_dang8_p2_b2_c6_ds6(self):
    # Dạng 8: Phân biệt hỗn số dương hợp lệ với cách viết sai (tử >= mẫu hoặc âm)
    q = random.choice([2, 3, 4, 5])
    b = random.choice([4, 5, 7, 8])
    r = random.choice([1, 2, 3])
    while r >= b or math.gcd(r, b) != 1:
        r = 1

    q2 = random.choice([2, 3, 4])
    b2 = random.choice([3, 4, 5])
    r2 = b2 + random.choice([1, 2])  # r2 > b2

    q3 = random.choice([2, 3, 4])
    b3 = random.choice([4, 5, 6])

    noidungcauhoi = ('Cho các cách viết sau: $A = %s\\dfrac{%s}{%s}$; $B = %s\\dfrac{%s}{%s}$; $C = %s\\dfrac{%s}{%s}$; $D = \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (q, r, b, q2, r2, b2, q3, b3, b3, q * b + r, b))

    l1 = [
        ('\\True Cách viết $A$ là một hỗn số dương có phần nguyên là $%s$ và phần phân số là $\\dfrac{%s}{%s}$' % (q, r, b),
         'Đúng. Cách viết $A = %s\\dfrac{%s}{%s}$ có phần nguyên dương $%s$ và phần phân số $\\dfrac{%s}{%s} < 1$ nên là một hỗn số dương.' % (q, r, b, q, r, b)),
        ('Cách viết $A$ bằng $\\dfrac{%s}{%s}$' % (q * r + b, b),
         'Sai. Đổi $%s\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s}$.' % (q, r, b, q, b, r, b, q * b + r, b))
    ]
    l2 = [
        ('\\True Cách viết $B$ không phải là hỗn số vì phần phân số $\\dfrac{%s}{%s}$ lớn hơn $1$' % (r2, b2),
         'Đúng. Phần phân số của hỗn số luôn phải nhỏ hơn $1$. Vì $\\dfrac{%s}{%s} > 1$ nên $%s\\dfrac{%s}{%s}$ không phải là hỗn số.' % (r2, b2, q2, r2, b2)),
        ('Cách viết $B$ là một hỗn số dương có phần nguyên là $%s$' % (q2),
         'Sai. Tuy có phần nguyên là $%s$, nhưng $\\dfrac{%s}{%s} > 1$ vi phạm quy ước phần phân số của hỗn số phải nhỏ hơn $1$.' % (q2, r2, b2))
    ]
    l3 = [
        ('\\True Cách viết $C$ cũng không phải là hỗn số vì $\\dfrac{%s}{%s} = 1$' % (b3, b3),
         'Đúng. Phần phân số của hỗn số bắt buộc phải nhỏ hơn hẳn $1$, mà $\\dfrac{%s}{%s} = 1$ nên $C$ không phải hỗn số (nếu hiểu tổng $%s + \\dfrac{%s}{%s}$ thì giá trị bằng $%s$).' % (b3, b3, q3, b3, b3, q3 + 1)),
        ('Cách viết $C$ là hỗn số bằng $%s$' % (q3),
         'Sai. $\\dfrac{%s}{%s} = 1 \\nless 1$ nên $C$ không phải là hỗn số.' % (b3, b3))
    ]
    l4 = [
        ('\\True Giá trị của phân số $D$ bằng đúng hỗn số $A$' % (),
         'Đúng. Ta có $%s\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s} = D$.' % (q, r, b, q, b, r, b, q * b + r, b)),
        ('Phân số $D$ nhỏ hơn $1$ nên không thể viết thành hỗn số dương',
         'Sai. Tử số $%s > %s$ nên $D > 1$ và viết được thành hỗn số dương $%s\\dfrac{%s}{%s}$.' % (q * b + r, b, q, r, b))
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
