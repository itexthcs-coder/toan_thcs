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
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang10_p3_b4_c6_ds7(self):
    def fmt_num(val):
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        return str(val).replace('.', ',')

    # Dạng 10: Tìm hệ số tỉ lệ từ điều kiện tích và hiệu bình phương
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            x1 = random.randint(2, 5)
            x2 = random.randint(x1 + 1, 9)
            k = random.randint(2, 5)
            y1 = x2 * k
            y2 = x1 * k
            a_val = x1 * y1
            hieu_bp = y1**2 - y2**2
            kq_str = fmt_num(a_val)
            if -999 < a_val < 9999 and len(kq_str) <= 4 and hieu_bp < 2000:
                break

        tabular_info = '''\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
Giá trị của $x$ & $x_1 = %s$ & $x_2 = %s$ \\\\
\\hline
Giá trị tương ứng của $y$ & $y_1$ & $y_2$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (x1, x2)

        noidungcauhoi = ('''Hai đại lượng dương $x$ và $y$ tỉ lệ nghịch với nhau. Khi $x_1 = %s$ và $x_2 = %s$ thì hai giá trị tương ứng $y_1, y_2$ thỏa mãn $y_1^2 - y_2^2 = %s$. Tìm hệ số tỉ lệ $a$.%s'''
                         % (x1, x2, hieu_bp, tabular_info))

        loigiai = ('''Vì $x$ và $y$ tỉ lệ nghịch với nhau nên ta có: $x_1 y_1 = x_2 y_2 = a \\Rightarrow %s y_1 = %s y_2 \\Rightarrow \\dfrac{y_1}{%s} = \\dfrac{y_2}{%s}$.\\\\
Đặt $\\dfrac{y_1}{%s} = \\dfrac{y_2}{%s} = k$ ($k > 0$ do $x, y > 0$), suy ra $y_1 = %sk$ và $y_2 = %sk$.\\\\
Thay vào điều kiện $y_1^2 - y_2^2 = %s$, ta được:\\\\
$(%sk)^2 - (%sk)^2 = %s \\Leftrightarrow %s k^2 - %s k^2 = %s \\Leftrightarrow %s k^2 = %s \\Leftrightarrow k^2 = %s$.\\\\
Vì $k > 0$ nên $k = %s$.\\\\
Suy ra $y_1 = %s \\cdot %s = %s$.\\\\
Vậy hệ số tỉ lệ $a = x_1 \\cdot y_1 = %s \\cdot %s = %s$.'''
                   % (x1, x2, x2, x1,
                      x2, x1, x2, x1,
                      hieu_bp,
                      x2, x1, hieu_bp, x2**2, x1**2, hieu_bp, x2**2 - x1**2, hieu_bp, k**2,
                      k,
                      x2, k, y1,
                      x1, y1, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    # Xuất câu trắc nghiệm trả lời ngắn chuẩn @sa
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               str(dapan) +
               '\\loigiai{ \n' +
               str(loigiai) +
               '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
