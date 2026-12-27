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

def bt_dang18_p2_b2_c6_ds6(self):
    # Dạng 18: Bài toán thực tế khảo sát môn thể thao yêu thích (so sánh các phân số)
    # 3 phan so: (bb, bd, bc)
    cfgs = [
        ((4, 5), (7, 10), (1, 2), 10, 'bóng bàn', 'bóng chuyền'),     # 8/10, 7/10, 5/10
        ((3, 4), (7, 12), (2, 3), 12, 'bóng bàn', 'bóng đá'),         # 9/12, 7/12, 8/12
        ((7, 10), (4, 5), (3, 4), 20, 'bóng đá', 'bóng bàn'),         # 14/20, 16/20, 15/20
        ((2, 3), (5, 6), (3, 5), 30, 'bóng đá', 'bóng chuyền')        # 20/30, 25/30, 18/30
    ]
    p_bb, p_bd, p_bc, mc, best_sport, worst_sport = random.choice(cfgs)
    f_bb = Fraction(p_bb[0], p_bb[1])
    f_bd = Fraction(p_bd[0], p_bd[1])
    f_bc = Fraction(p_bc[0], p_bc[1])
    t_bb = p_bb[0] * (mc // p_bb[1])
    t_bd = p_bd[0] * (mc // p_bd[1])
    t_bc = p_bc[0] * (mc // p_bc[1])

    noidungcauhoi = ('Khảo sát sở thích thể thao của học sinh lớp $6A$ (mỗi bạn có thể thích nhiều môn) cho kết quả: có $\\dfrac{%s}{%s}$ số học sinh thích bóng bàn, $\\dfrac{%s}{%s}$ số học sinh thích bóng đá và $\\dfrac{%s}{%s}$ số học sinh thích bóng chuyền. Xét tính đúng, sai của các khẳng định sau:' % (p_bb[0], p_bb[1], p_bd[0], p_bd[1], p_bc[0], p_bc[1]))

    l1 = [
        ('\\True Mẫu số chung nhỏ nhất để quy đồng ba phân số trên là $%s$' % (mc),
         'Đúng. Ta có $\\text{BCNN}(%s, %s, %s) = %s$.' % (p_bb[1], p_bd[1], p_bc[1], mc)),
        ('Mẫu số chung nhỏ nhất của ba phân số trên là $%s$' % (p_bb[1] * p_bd[1] * p_bc[1]),
         'Sai. $\\text{BCNN}(%s, %s, %s) = %s$ nhỏ hơn tích các mẫu.' % (p_bb[1], p_bd[1], p_bc[1], mc))
    ]
    l2 = [
        ('\\True Quy đồng về mẫu chung $%s$, các tỉ lệ tương ứng là $\\dfrac{%s}{%s}$, $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$' % (mc, t_bb, mc, t_bd, mc, t_bc, mc),
         'Đúng. Bóng bàn: $\\dfrac{%s}{%s}$; bóng đá: $\\dfrac{%s}{%s}$; bóng chuyền: $\\dfrac{%s}{%s}$.' % (t_bb, mc, t_bd, mc, t_bc, mc)),
        ('Số học sinh thích bóng đá nhiều hơn số học sinh thích bóng bàn' if f_bd < f_bb else 'Số học sinh thích bóng bàn nhiều hơn số học sinh thích bóng đá',
         'Sai. So sánh tử số khi cùng mẫu $%s$ ta có $%s$ và $%s$.' % (mc, t_bb, t_bd))
    ]
    l3 = [
        ('\\True Môn thể thao được học sinh lớp $6A$ yêu thích nhất là môn %s' % (best_sport),
         'Đúng. Khi quy đồng về cùng mẫu $%s$, môn %s có tử số lớn nhất trong ba môn nên được yêu thích nhất.' % (mc, best_sport)),
        ('Môn thể thao được học sinh lớp $6A$ yêu thích nhất là môn %s' % (worst_sport),
         'Sai. Môn %s có tỉ lệ nhỏ nhất trong ba môn (môn được yêu thích nhất là %s).' % (worst_sport, best_sport))
    ]
    l4 = [
        ('\\True Cả ba phân số biểu thị tỉ lệ yêu thích ba môn thể thao đều nhỏ hơn $1$',
         'Đúng. Trong ba phân số $\\dfrac{%s}{%s}$, $\\dfrac{%s}{%s}$, $\\dfrac{%s}{%s}$, tử số đều nhỏ hơn mẫu số nên cả ba phân số đều nhỏ hơn $1$.' % (p_bb[0], p_bb[1], p_bd[0], p_bd[1], p_bc[0], p_bc[1])),
        ('Số học sinh thích môn bóng chuyền nhiều hơn một nửa số học sinh cả lớp' if f_bc <= Fraction(1, 2) else 'Số học sinh thích môn bóng chuyền ít hơn một nửa số học sinh cả lớp',
         'Sai. Tỉ lệ thích bóng chuyền là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (p_bc[0], p_bc[1], t_bc, mc))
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
