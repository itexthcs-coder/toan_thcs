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


def bt_dang13_p2_b3_c6_ds6(self):
    # Dạng 13: Tổng dãy phân số quy luật khử liên tiếp 1/(k(k+1)) = 1/k - 1/(k+1)
    n1 = random.randint(2, 5)
    n2 = n1 + random.randint(4, 8)
    S = Fraction(1, n1) - Fraction(1, n2 + 1)
    comp = Fraction(1, n1)

    noidungcauhoi = ('Cho tổng $S = \\dfrac{1}{%s \\cdot %s} + \\dfrac{1}{%s \\cdot %s} + \\dots + \\dfrac{1}{%s \\cdot %s}$. Xét tính đúng, sai của các khẳng định sau:' % (n1, n1 + 1, n1 + 1, n1 + 2, n2, n2 + 1))

    l1 = [
        ('\\True Mỗi số hạng đều tách được theo công thức $\\dfrac{1}{k(k + 1)} = \\dfrac{1}{k} - \\dfrac{1}{k + 1}$, chẳng hạn $\\dfrac{1}{%s \\cdot %s} = \\dfrac{1}{%s} - \\dfrac{1}{%s}$' % (n1, n1 + 1, n1, n1 + 1),
         'Đúng. Vì $\\dfrac{1}{k} - \\dfrac{1}{k + 1} = \\dfrac{(k + 1) - k}{k(k + 1)} = \\dfrac{1}{k(k + 1)}$.'),
        ('Mỗi số hạng tách được thành $\\dfrac{1}{k(k + 1)} = \\dfrac{1}{k} + \\dfrac{1}{k + 1}$',
         'Sai. $\\dfrac{1}{k} + \\dfrac{1}{k + 1} = \\dfrac{2k + 1}{k(k + 1)} \\neq \\dfrac{1}{k(k + 1)}$.')
    ]
    l2 = [
        ('\\True Sau khi rút gọn các cặp phân số đối nhau liên tiếp, ta còn $S = \\dfrac{1}{%s} - \\dfrac{1}{%s}$' % (n1, n2 + 1),
         'Đúng. Các phân số ở giữa triệt tiêu từng cặp (ví dụ $-\\dfrac{1}{%s} + \\dfrac{1}{%s} = 0$), chỉ còn số đầu và số cuối.' % (n1 + 1, n1 + 1)),
        ('Sau khi rút gọn các số hạng ở giữa, ta được $S = \\dfrac{1}{%s} - \\dfrac{1}{%s}$' % (n1, n2),
         'Sai. Số hạng cuối cùng tách thành $\\dfrac{1}{%s} - \\dfrac{1}{%s}$ nên phần còn lại cuối cùng phải là $-\\dfrac{1}{%s}$.' % (n2, n2 + 1, n2 + 1))
    ]
    l3 = [
        ('\\True Giá trị rút gọn của tổng $S$ bằng $\\dfrac{%s}{%s}$' % (S.numerator, S.denominator),
         'Đúng. $S = \\dfrac{1}{%s} - \\dfrac{1}{%s} = \\dfrac{%s}{%s}$.' % (n1, n2 + 1, S.numerator, S.denominator)),
        ('Giá trị của tổng $S$ bằng $\\dfrac{%s}{%s}$' % (S.numerator + 2, S.denominator),
         'Sai. Tính đúng: $S = \\dfrac{1}{%s} - \\dfrac{1}{%s} = \\dfrac{%s}{%s}$.' % (n1, n2 + 1, S.numerator, S.denominator))
    ]
    l4 = [
        ('\\True Tổng $S$ luôn nhỏ hơn $\\dfrac{1}{%s}$' % (n1),
         'Đúng. Vì $S = \\dfrac{1}{%s} - \\dfrac{1}{%s} < \\dfrac{1}{%s}$.' % (n1, n2 + 1, n1)),
        ('Tổng $S$ lớn hơn $\\dfrac{1}{%s}$' % (n1),
         'Sai. Vì trừ đi $\\dfrac{1}{%s} > 0$ nên $S < \\dfrac{1}{%s}$.' % (n2 + 1, n1))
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
