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


def bt_dang15_p2_b3_c6_ds6(self):
    # Dạng 15: Tìm hai phân số A và B khi biết tổng A + B và hiệu A - B (hoặc kiểm chứng điều kiện tổng - hiệu)
    while True:
        b1, b2 = random.sample([3, 4, 5, 6, 8], 2)
        a1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        fA = Fraction(a1, b1)
        fB = Fraction(a2, b2)
        if fA <= fB:
            continue
        fS = fA + fB
        fD = fA - fB
        if fS.denominator > 1 and fD.denominator > 1:
            break

    twoA = 2 * fA
    twoB = 2 * fB

    noidungcauhoi = ('Tìm hai phân số $A$ và $B$ biết rằng $A + B = \\dfrac{%s}{%s}$ và $A - B = \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (fS.numerator, fS.denominator, fD.numerator, fD.denominator))

    l1 = [
        ('\\True Cộng vế theo vế hai đẳng thức ta được $2A = (A + B) + (A - B) = \\dfrac{%s}{%s}$' % (twoA.numerator, twoA.denominator) if twoA.denominator > 1 else '\\True Cộng vế theo vế hai đẳng thức ta được $2A = %s$' % twoA.numerator,
         'Đúng. $(A + B) + (A - B) = 2A = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = %s$.' % (fS.numerator, fS.denominator, fD.numerator, fD.denominator, ('\\dfrac{%s}{%s}' % (twoA.numerator, twoA.denominator) if twoA.denominator > 1 else str(twoA.numerator)))),
        ('Tổng $(A + B) + (A - B)$ bằng $2B$',
         'Sai. $(A + B) + (A - B) = 2A$ (do $+B$ và $-B$ triệt tiêu nhau).')
    ]
    l2 = [
        ('\\True Phân số lớn $A$ bằng $\\dfrac{%s}{%s}$' % (fA.numerator, fA.denominator),
         'Đúng. $A = \\dfrac{%s}{%s}$, thỏa mãn $A + B = \\dfrac{%s}{%s}$ và $A - B = \\dfrac{%s}{%s}$.' % (fA.numerator, fA.denominator, fS.numerator, fS.denominator, fD.numerator, fD.denominator)),
        ('Phân số $A$ bằng $\\dfrac{%s}{%s}$' % (fB.numerator, fB.denominator),
         'Sai. Vì $A - B > 0$ nên $A > B$; $\\dfrac{%s}{%s}$ là phân số $B$, còn $A = \\dfrac{%s}{%s}$.' % (fB.numerator, fB.denominator, fA.numerator, fA.denominator))
    ]
    l3 = [
        ('\\True Phân số bé $B$ bằng $\\dfrac{%s}{%s}$' % (fB.numerator, fB.denominator),
         'Đúng. $B = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (fS.numerator, fS.denominator, fA.numerator, fA.denominator, fB.numerator, fB.denominator)),
        ('Phân số $B$ nhỏ hơn $0$',
         'Sai. Vì $A = \\dfrac{%s}{%s} < \\dfrac{%s}{%s} = A + B$ nên $B = \\dfrac{%s}{%s} > 0$.' % (fA.numerator, fA.denominator, fS.numerator, fS.denominator, fB.numerator, fB.denominator))
    ]
    l4 = [
        ('\\True Biết $2B = (A + B) - (A - B) = %s$' % ('\\dfrac{%s}{%s}' % (twoB.numerator, twoB.denominator) if twoB.denominator > 1 else str(twoB.numerator)),
         'Đúng. $(A + B) - (A - B) = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = 2B$.' % (fS.numerator, fS.denominator, fD.numerator, fD.denominator)),
        ('Hiệu giữa hai lần phân số $A$ và phân số $B$ bằng tổng $A + B$',
         'Sai. $2A - B$ không bằng $A + B$ vì $A \\neq 2B$.') if fA != 2 * fB else
        ('Số đối của phân số $B$ là $\\dfrac{%s}{%s}$' % (fB.numerator, fB.denominator),
         'Sai. Số đối của phân số dương $B$ là $-\\dfrac{%s}{%s}$.' % (fB.numerator, fB.denominator))
    ]

    while True:
        ds = [random.choice(l1), random.choice(l2), random.choice(l3), random.choice(l4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True ')) <= 3:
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
