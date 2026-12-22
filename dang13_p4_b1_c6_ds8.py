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


def bt_dang13_p4_b1_c6_ds8(self):
    # Dạng 13: Tìm giá trị lớn nhất và giá trị nhỏ nhất của phân thức dạng (bx + c)/(x^2 + 1)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        p = random.choice([1, 2, 3, 4])
        u = random.choice([k for k in [1, 2, 3, 4] if k != p])
        s = random.choice([1, -1])

        M = p * p
        m = -u * u
        b = 2 * s * p * u
        c = p * p - u * u

        c_str = '+ %s' % c if c > 0 else '- %s' % abs(c)
        num_str = '%sx %s' % (b, c_str)

        px = 'x' if p == 1 else '%sx' % p
        ux = 'x' if u == 1 else '%sx' % u
        p2x2 = 'x^2' if M == 1 else '%sx^2' % M
        u2x2 = 'x^2' if (-m) == 1 else '%sx^2' % (-m)

        sq_max = '%s - %s' % (px, u) if s > 0 else '%s + %s' % (px, u)
        sq_max_exp = '%s - %sx + %s' % (p2x2, abs(b), -m) if s > 0 else '%s + %sx + %s' % (p2x2, abs(b), -m)
        x_max = Rational(s * u, p)

        sq_min = '%s + %s' % (ux, p) if s > 0 else '%s - %s' % (ux, p)
        sq_min_exp = '%s + %sx + %s' % (u2x2, abs(b), M) if s > 0 else '%s - %sx + %s' % (u2x2, abs(b), M)
        x_min = Rational(-s * p, u)

        num_sub_str = '-(%sx %s)' % (b, c_str) if b > 0 else '+ %sx %s' % (abs(b), '+ %s' % abs(c) if c < 0 else '- %s' % c)
        # M(x^2 + 1) - (bx + c)
        max_expand = '%s(x^2 + 1) - (%s)' % (M, num_str)
        min_add = '%s + %s' % (num_str, -m)
        min_add_b = '+ %sx' % b if b > 0 else '- %sx' % abs(b)
        min_add_c = '+ %s' % (-m)

        noidungcauhoi = ('Cho phân thức $F = \\dfrac{%s}{x^2 + 1}$. Chứng minh rằng $%s \\le F \\le %s$ với mọi số thực $x$, từ đó chỉ ra giá trị lớn nhất và giá trị nhỏ nhất của $F$.'
                         % (num_str, m, M))
        
        loigiai = ('Vì $x^2 + 1 \\ge 1 > 0$ với mọi $x \\in \\mathbb{R}$ nên phân thức $F$ xác định với mọi số thực $x$.\\\\\n'
                   '- Xét hiệu $%s - F$: $%s - \\dfrac{%s}{x^2 + 1} = \\dfrac{%s}{x^2 + 1} = \\dfrac{%s}{x^2 + 1} = \\dfrac{(%s)^2}{x^2 + 1} \\ge 0$ với mọi $x \\in \\mathbb{R}$.\\\\\n'
                   'Suy ra $F \\le %s$ với mọi $x$, dấu "$=$" xảy ra khi $%s = 0 \\Leftrightarrow x = %s$.\\\\\n'
                   '- Xét hiệu $F - (%s)$: $\\dfrac{%s}{x^2 + 1} + %s = \\dfrac{%s %s %s}{x^2 + 1} = \\dfrac{%s}{x^2 + 1} = \\dfrac{(%s)^2}{x^2 + 1} \\ge 0$ với mọi $x \\in \\mathbb{R}$.\\\\\n'
                   'Suy ra $F \\ge %s$ với mọi $x$, dấu "$=$" xảy ra khi $%s = 0 \\Leftrightarrow x = %s$.\\\\\n'
                   'Vậy $%s \\le F \\le %s$ với mọi $x \\in \\mathbb{R}$; giá trị lớn nhất của $F$ là $%s$ (tại $x = %s$) và giá trị nhỏ nhất của $F$ là $%s$ (tại $x = %s$).'
                   % (M, M, num_str, max_expand, sq_max_exp, sq_max,
                      M, sq_max, latex(x_max),
                      m, num_str, -m, num_str, '+', -m, sq_min_exp, sq_min,
                      m, sq_min, latex(x_min),
                      m, M, M, latex(x_max), m, latex(x_min)))

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
