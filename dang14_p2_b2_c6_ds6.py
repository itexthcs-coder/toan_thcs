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

def bt_dang14_p2_b2_c6_ds6(self):
    # Dạng 14: So sánh hai phân số dương có tử hoặc mẫu gần bằng nhau (phần bù tới 1)
    # Cap: (n - 1)/n va (m - 1)/m -> so sanh voi 1 - 1/n va 1 - 1/m (hoac quy dong voi 2n, 2m nho gon)
    n1 = random.choice([19, 23, 29, 31, 37])
    n2 = n1 + random.choice([2, 4, 6])
    # Cap 1: (n1-1)/n1 vs (n2-1)/n2 -> vi 1/n1 > 1/n2 nen (n1-1)/n1 < (n2-1)/n2
    # Cap 2: (n1+1)/n1 vs (n2+1)/n2 -> vi 1 + 1/n1 > 1 + 1/n2 nen (n1+1)/n1 > (n2+1)/n2

    noidungcauhoi = ('Cho bốn phân số dương: $A = \\dfrac{%s}{%s}$; $B = \\dfrac{%s}{%s}$; $C = \\dfrac{%s}{%s}$; $D = \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (n1 - 1, n1, n2 - 1, n2, n1 + 1, n1, n2 + 1, n2))

    l1 = [
        ('\\True Cả hai phân số $A$ và $B$ đều nhỏ hơn $1$, trong đó $A < B$' % (),
         'Đúng. Ta thấy $A + \\dfrac{1}{%s} = 1$ và $B + \\dfrac{1}{%s} = 1$. Vì $%s < %s$ nên $\\dfrac{1}{%s} > \\dfrac{1}{%s}$ (quy đồng tử là $1$: mẫu nào lớn hơn thì phân số nhỏ hơn), suy ra $A < B$.' % (n1, n2, n1, n2, n1, n2)),
        ('Phân số $A$ lớn hơn phân số $B$ vì $%s < %s$' % (n1, n2),
         'Sai. Phần bù tới $1$ của $A$ là $\\dfrac{1}{%s}$ lớn hơn phần bù tới $1$ của $B$ là $\\dfrac{1}{%s}$, nên $A < B$.' % (n1, n2))
    ]
    l2 = [
        ('\\True Hai phân số $C$ và $D$ viết dưới dạng hỗn số dương lần lượt là $1\\dfrac{1}{%s}$ và $1\\dfrac{1}{%s}$' % (n1, n2),
         'Đúng. Vì $\\dfrac{%s}{%s} = 1 + \\dfrac{1}{%s} = 1\\dfrac{1}{%s}$ và $\\dfrac{%s}{%s} = 1 + \\dfrac{1}{%s} = 1\\dfrac{1}{%s}$.' % (n1 + 1, n1, n1, n1, n2 + 1, n2, n2, n2)),
        ('Phân số $C$ nhỏ hơn $D$ vì tử số $%s < %s$' % (n1 + 1, n2 + 1),
         'Sai. Đổi sang hỗn số ta có $C = 1\\dfrac{1}{%s}$ và $D = 1\\dfrac{1}{%s}$; vì $\\dfrac{1}{%s} > \\dfrac{1}{%s}$ nên $C > D$.' % (n1, n2, n1, n2))
    ]
    l3 = [
        ('\\True So sánh $C$ và $D$ ta được $C > D$' % (),
         'Đúng. Ta có $C = 1\\dfrac{1}{%s} = 1 + \\dfrac{1}{%s}$ và $D = 1\\dfrac{1}{%s} = 1 + \\dfrac{1}{%s}$. Vì $\\dfrac{1}{%s} > \\dfrac{1}{%s}$ (cùng tử $1$, mẫu $%s < %s$) nên $C > D$.' % (n1, n1, n2, n2, n1, n2, n1, n2)),
        ('Cả hai phân số $B$ và $D$ đều bằng nhau vì có chung mẫu số $%s$' % (n2),
         'Sai. Phân số $B = \\dfrac{%s}{%s} < 1$ còn $D = \\dfrac{%s}{%s} > 1$, nên $B < D$.' % (n2 - 1, n2, n2 + 1, n2))
    ]
    l4 = [
        ('\\True Thứ tự từ bé đến lớn của cả bốn phân số là: $A < B < D < C$' % (),
         'Đúng. Ta có $A < B < 1 < D < C$, suy ra $A < B < D < C$.'),
        ('Thứ tự từ bé đến lớn của bốn phân số là: $A < B < C < D$' % (),
         'Sai. Do $C > D > 1$ nên thứ tự đúng từ bé đến lớn là $A < B < D < C$.')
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
