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

def bt_dang4_p2_b2_c6_ds6(self):
    # Dạng 4: Kiểm tra các mệnh đề so sánh phân số cùng mẫu âm, cùng mẫu dương và khác mẫu
    m = random.choice([7, 9, 11, 13])
    t1 = random.choice([-12, -10, -8])
    t2 = random.choice([-7, -5, -3])

    p = random.choice([3, 5, 7])
    q1 = random.choice([17, 19, 23])
    q2 = random.choice([31, 37, 43])

    noidungcauhoi = ('Xét tính đúng, sai của các khẳng định sau về so sánh phân số:')

    l1 = [
        ('\\True Trong hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$, phân số lớn hơn là $\\dfrac{%s}{%s}$' % (t1, m, t2, m, t2, m),
         'Đúng. Hai phân số có cùng mẫu dương $%s$, vì $%s > %s$ nên $\\dfrac{%s}{%s} > \\dfrac{%s}{%s}$.' % (m, t2, t1, t2, m, t1, m)),
        ('Phân số $\\dfrac{%s}{%s}$ lớn hơn phân số $\\dfrac{%s}{%s}$ vì $%s > %s$' % (t1, m, t2, m, abs(t1), abs(t2)),
         'Sai. So sánh hai số nguyên âm ta có $%s < %s$, nên $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.' % (t1, t2, t1, m, t2, m))
    ]
    l2 = [
        ('\\True Phân số $\\dfrac{%s}{-%s}$ lớn hơn phân số $\\dfrac{%s}{-%s}$' % (-t2, m, -t1, m),
         'Đúng. Đưa về mẫu dương: $\\dfrac{%s}{-%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{-%s} = \\dfrac{%s}{%s}$. Vì $%s > %s$ nên $\\dfrac{%s}{-%s} > \\dfrac{%s}{-%s}$.' % (-t2, m, t2, m, -t1, m, t1, m, t2, t1, -t2, m, -t1, m)),
        ('Vì $%s < %s$ nên $\\dfrac{%s}{-%s} < \\dfrac{%s}{-%s}$' % (-t2, -t1, -t2, m, -t1, m),
         'Sai. Quy tắc so sánh tử số chỉ áp dụng khi mẫu số \\textbf{dương}. Khi đưa về mẫu dương $%s$, tử số trở thành $%s > %s$ nên $\\dfrac{%s}{-%s} > \\dfrac{%s}{-%s}$.' % (m, t2, t1, -t2, m, -t1, m))
    ]
    l3 = [
        ('\\True Không cần quy đồng mẫu số, ta có ngay $\\dfrac{-%s}{%s} < \\dfrac{%s}{%s}$' % (p, q1, p - 1, q2),
         'Đúng. Vì $\\dfrac{-%s}{%s} < 0$ và $0 < \\dfrac{%s}{%s}$ nên $\\dfrac{-%s}{%s} < \\dfrac{%s}{%s}$.' % (p, q1, p - 1, q2, p, q1, p - 1, q2)),
        ('Phân số $\\dfrac{-%s}{%s}$ lớn hơn $\\dfrac{%s}{%s}$ vì có mẫu số $%s < %s$' % (p, q1, p - 1, q2, q1, q2),
         'Sai. Mọi phân số âm đều nhỏ hơn mọi phân số dương.')
    ]
    c_pos = random.choice([19, 25, 31])
    l4 = [
        ('\\True Phân số $\\dfrac{%s}{%s}$ nhỏ hơn $1$, còn phân số $\\dfrac{%s}{%s}$ lớn hơn $1$' % (c_pos, c_pos + 3, c_pos + 4, c_pos),
         'Đúng. Vì $%s < %s$ nên $\\dfrac{%s}{%s} < \\dfrac{%s}{%s} = 1$; còn $%s > %s$ nên $\\dfrac{%s}{%s} > \\dfrac{%s}{%s} = 1$.' % (c_pos, c_pos + 3, c_pos, c_pos + 3, c_pos + 3, c_pos + 3, c_pos + 4, c_pos, c_pos + 4, c_pos, c_pos, c_pos)),
        ('Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ đều lớn hơn $1$' % (c_pos, c_pos + 3, c_pos + 4, c_pos),
         'Sai. Phân số dương có tử nhỏ hơn mẫu ($\\dfrac{%s}{%s}$) luôn nhỏ hơn $1$.' % (c_pos, c_pos + 3))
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
