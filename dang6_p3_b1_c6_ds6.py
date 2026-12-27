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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D

def bt_dang6_p3_b1_c6_ds6(self):
    # Dạng 6: Tìm giá trị nguyên lớn nhất (hoặc tích nghiệm) của x thỏa mãn (x - m)/b = c/(x - m)
    triples = [(2, 8, 4), (3, 12, 6), (4, 9, 6), (2, 18, 6), (3, 27, 9), (4, 16, 8), (5, 20, 10)]
    b, c, k = random.choice(triples)
    if random.choice([True, False]):
        b_s, c_s = b, c
    else:
        b_s, c_s = -b, -c
    m = random.choice([-7, -5, -3, 2, 3, 4, 6])
    x1 = m + k
    x2 = m - k
    ask_type = random.choice(['max', 'prod'])

    if m > 0:
        expr = 'x - %s' % m
        step_solve = '$x - %s = %s \\Rightarrow x = %s$ hoặc $x - %s = -%s \\Rightarrow x = %s$' % (m, k, x1, m, k, x2)
    else:
        expr = 'x + %s' % (-m)
        step_solve = '$x + %s = %s \\Rightarrow x = %s$ hoặc $x + %s = -%s \\Rightarrow x = %s$' % (-m, k, x1, -m, k, x2)

    if ask_type == 'max':
        ans = max(x1, x2)
        kq_str = str(ans)
        noidungcauhoi = ('Tìm số nguyên $x$ lớn nhất thỏa mãn đẳng thức $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (expr, b_s, c_s, expr))
        loigiai = ('Áp dụng quy tắc bằng nhau của hai phân số:\\\\$(%s) \\cdot (%s) = (%s) \\cdot (%s) = %s = %s^2 = (-%s)^2$.\\\\Do đó %s.\\\\Giá trị nguyên lớn nhất của $x$ là $%s$.' % (expr, expr, b_s, c_s, k * k, k, k, step_solve, kq_str))
    else:
        ans = x1 * x2
        kq_str = str(ans)
        noidungcauhoi = ('Tính tích tất cả các số nguyên $x$ thỏa mãn đẳng thức $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (expr, b_s, c_s, expr))
        loigiai = ('Áp dụng quy tắc bằng nhau của hai phân số:\\\\$(%s)^2 = (%s) \\cdot (%s) = %s$.\\\\Suy ra %s.\\\\Tích tất cả các giá trị $x$ tìm được là: $(%s) \\cdot (%s) = %s$.\\\\Vậy đáp án là $%s$.' % (expr, b_s, c_s, k * k, step_solve, x1, x2, kq_str, kq_str))

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
