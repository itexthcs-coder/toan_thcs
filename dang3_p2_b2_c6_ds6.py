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

def bt_dang3_p2_b2_c6_ds6(self):
    # Dạng 3: Quy đồng hai phân số có mẫu số viết dưới dạng tích các lũy thừa nguyên tố
    e2_a = random.choice([2, 3])
    e3_a = random.choice([1, 2])
    e2_b = random.choice([1, 2, 3])
    e3_b = random.choice([2, 3])
    while (e2_a, e3_a) == (e2_b, e3_b):
        e3_b = 3
    m1_val = (2 ** e2_a) * (3 ** e3_a)
    m2_val = (2 ** e2_b) * (3 ** e3_b)
    mc_e2 = max(e2_a, e2_b)
    mc_e3 = max(e3_a, e3_b)
    mc_val = (2 ** mc_e2) * (3 ** mc_e3)
    tsp1 = mc_val // m1_val
    tsp2 = mc_val // m2_val

    a1 = random.choice([5, 7, 11])
    a2 = random.choice([-7, -5, -1])

    def fmt_pow(p2, p3):
        s2 = '2' if p2 == 1 else '2^{%s}' % p2
        s3 = '3' if p3 == 1 else '3^{%s}' % p3
        return '%s \\cdot %s' % (s2, s3)

    m1_str = fmt_pow(e2_a, e3_a)
    m2_str = fmt_pow(e2_b, e3_b)
    mc_str = fmt_pow(mc_e2, mc_e3)

    noidungcauhoi = ('Cho hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a1, m1_str, a2, m2_str))

    l1 = [
        ('\\True Mẫu số chung nhỏ nhất của hai phân số là $%s = %s$' % (mc_str, mc_val),
         'Đúng. $\\text{BCNN}(%s, %s) = %s = %s$.' % (m1_str, m2_str, mc_str, mc_val)),
        ('Mẫu số chung nhỏ nhất của hai phân số là $%s$' % (fmt_pow(min(e2_a, e2_b), min(e3_a, e3_b))),
         'Sai. $%s$ là ước chung lớn nhất của hai mẫu, không phải bội chung nhỏ nhất; mẫu chung nhỏ nhất phải là $%s = %s$.' % (fmt_pow(min(e2_a, e2_b), min(e3_a, e3_b)), mc_str, mc_val))
    ]
    l2 = [
        ('\\True Thừa số phụ của phân số thứ nhất là $%s$, của phân số thứ hai là $%s$' % (tsp1, tsp2),
         'Đúng. Lấy mẫu chung $%s$ chia cho hai mẫu $%s$ và $%s$ ta được các thừa số phụ lần lượt là $%s$ và $%s$.' % (mc_val, m1_val, m2_val, tsp1, tsp2)),
        ('Thừa số phụ của cả hai phân số đều bằng $%s$' % (tsp1 * tsp2 if tsp1 != tsp2 else tsp1 + 1),
         'Sai. Hai mẫu số khác nhau nên thừa số phụ tương ứng là $%s$ và $%s$.' % (tsp1, tsp2))
    ]
    t1_new = a1 * tsp1
    t2_new = a2 * tsp2
    l3 = [
        ('\\True Sau khi quy đồng về mẫu chung $%s$, hai phân số trở thành $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (mc_val, t1_new, mc_val, t2_new, mc_val),
         'Đúng. Nhân tử và mẫu của phân số thứ nhất với $%s$ được $\\dfrac{%s}{%s}$; nhân phân số thứ hai với $%s$ được $\\dfrac{%s}{%s}$.' % (tsp1, t1_new, mc_val, tsp2, t2_new, mc_val)),
        ('Sau khi quy đồng về mẫu chung $%s$, hai phân số có tử số là $%s$ và $%s$' % (mc_val, a1, a2),
         'Sai. Khi quy đồng mẫu thì phải nhân cả tử số với thừa số phụ tương ứng, được $%s$ và $%s$.' % (t1_new, t2_new))
    ]
    l4 = [
        ('\\True Phân số $\\dfrac{%s}{%s}$ lớn hơn phân số $\\dfrac{%s}{%s}$' % (a1, m1_str, a2, m2_str),
         'Đúng. Do phân số thứ nhất dương và phân số thứ hai âm (hoặc từ tử số quy đồng $%s > %s$) nên $\\dfrac{%s}{%s} > \\dfrac{%s}{%s}$.' % (t1_new, t2_new, a1, m1_str, a2, m2_str)),
        ('Không thể so sánh trực tiếp hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ vì có tử số khác dấu' % (a1, m1_str, a2, m2_str),
         'Sai. Chính vì một phân số dương và một phân số âm nên $\\dfrac{%s}{%s} > 0 > \\dfrac{%s}{%s}$.' % (a1, m1_str, a2, m2_str))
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
