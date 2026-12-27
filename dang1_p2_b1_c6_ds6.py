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

def bt_dang1_p2_b1_c6_ds6(self):
    # Dạng 1: Phân loại các cách viết phân số hợp lệ và không hợp lệ
    a1 = random.choice([-7, -5, -3, 3, 5, 7])
    b1 = random.choice([-8, -4, 4, 8, 9])
    dec_tu = random.choice(['1,5', '2,5', '-3,4', '0,8'])
    b2 = random.choice([-5, 6, 7, -9])
    a3 = random.choice([-6, -2, 4, 9])
    b4 = random.choice([-11, -7, 5, 13])

    noidungcauhoi = ('Cho bốn cách viết sau: $A = \\dfrac{%s}{%s}$; $B = \\dfrac{%s}{%s}$; $C = \\dfrac{%s}{0}$; $D = \\dfrac{0}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a1, b1, dec_tu, b2, a3, b4))

    l1 = [
        ('\\True Cách viết $A$ cho ta một phân số với tử số là $%s$ và mẫu số là $%s$' % (a1, b1),
         'Đúng. Vì $%s \\in \\mathbb{Z}$, $%s \\in \\mathbb{Z}$ và $%s \\neq 0$ nên $A = \\dfrac{%s}{%s}$ là một phân số có tử số là $%s$, mẫu số là $%s$.' % (a1, b1, b1, a1, b1, a1, b1)),
        ('Cách viết $A$ không phải là phân số vì có chứa số nguyên âm',
         'Sai. Theo khái niệm mở rộng phân số, tử số và mẫu số đều là số nguyên (có thể âm), chỉ cần mẫu số khác $0$, nên $A$ là một phân số.')
    ]
    l2 = [
        ('\\True Cách viết $B$ không phải là phân số vì tử số $%s$ không phải là số nguyên' % (dec_tu),
         'Đúng. Trong phân số $\\dfrac{a}{b}$ thì $a, b$ bắt buộc phải là các số nguyên; vì $%s \\notin \\mathbb{Z}$ nên $B$ không phải là phân số.' % (dec_tu)),
        ('Cách viết $B$ là một phân số có tử số là $%s$ và mẫu số là $%s$' % (dec_tu, b2),
         'Sai. Tử số $%s$ là số thập phân, không phải số nguyên, nên $B$ không phải là phân số.' % (dec_tu))
    ]
    l3 = [
        ('\\True Cách viết $C$ không phải là phân số vì mẫu số bằng $0$',
         'Đúng. Điều kiện của phân số $\\dfrac{a}{b}$ là mẫu số $b \\neq 0$, nên $C = \\dfrac{%s}{0}$ không phải là phân số.' % (a3)),
        ('Cách viết $C$ là một phân số có giá trị bằng $0$',
         'Sai. Mẫu số không được phép bằng $0$, nên $C$ không phải là phân số (và càng không có giá trị bằng $0$).')
    ]
    l4 = [
        ('\\True Cách viết $D$ là một phân số có tử số bằng $0$ và giá trị bằng $0$',
         'Đúng. Vì $0 \\in \\mathbb{Z}$ và $%s \\in \\mathbb{Z}, %s \\neq 0$ nên $D = \\dfrac{0}{%s}$ là phân số với tử số $0$, mẫu số $%s$ và có giá trị bằng $0 : (%s) = 0$.' % (b4, b4, b4, b4, b4)),
        ('Cách viết $D$ không phải là phân số vì tử số bằng $0$',
         'Sai. Phân số chỉ yêu cầu mẫu số khác $0$, còn tử số vẫn có thể bằng $0$. Do đó $D$ là một phân số.')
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
