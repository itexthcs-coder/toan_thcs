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

def bt_dang7_p3_b3_c7_ds7(self):
    # Dạng 7: Cộng hai đa thức hệ số phân số (triệt tiêu bậc 3 và bậc 1) rồi tính giá trị
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Chọn các cặp phân số cho x^2 sao cho tổng có mẫu là 5 hoặc 10
        pairs = [
            (Rational(-1, 2), Rational(9, 10)),   # tổng = 2/5 = 0.4
            (Rational(-1, 4), Rational(3, 4)),    # tổng = 1/2 = 0.5
            (Rational(-2, 5), Rational(7, 10)),   # tổng = 3/10 = 0.3
            (Rational(-1, 5), Rational(4, 5)),    # tổng = 3/5 = 0.6
            (Rational(-3, 4), Rational(5, 4)),    # tổng = 1/2 = 0.5
        ]
        f2_a, f2_b = random.choice(pairs)
        sum_f2 = f2_a + f2_b
        
        f3 = random.choice([Rational(2, 3), Rational(3, 4), Rational(3, 5), Rational(5, 6)])
        c1 = random.randint(2, 6)
        c0_a = random.randint(-5, -1)
        c0_b = random.randint(3, 9)
        sum_c0 = c0_a + c0_b
        
        # Chọn x0 là bội của mẫu số sum_f2 để kết quả nguyên đẹp
        den = sum_f2.q
        k_mult = random.choice([-2, -1, 1, 2])
        x0 = k_mult * den if den > 2 else k_mult * 4
        
        kq = int(sum_f2 * (x0 ** 2) + sum_c0)
        
        noidungcauhoi = ('''Cho hai đa thức $A(x) = %sx^3 %sx^2 + %sx %s$ và $B(x) = -%sx^3 + %sx^2 - %sx + %s$. Tính giá trị của đa thức $C(x) = A(x) + B(x)$ tại $x = %s$.'''
                         % (latex(f3), latex(f2_a), c1, c0_a, latex(f3), latex(f2_b), c1, c0_b, x0))
        
        loigiai = ('''Ta thực hiện phép cộng hai đa thức $A(x)$ và $B(x)$ bằng cách nhóm các hạng tử cùng bậc:\\\\
$C(x) = A(x) + B(x)$\\\\
$= \\left(%sx^3 %sx^2 + %sx %s\\right) + \\left(-%sx^3 + %sx^2 - %sx + %s\\right)$\\\\
$= \\left(%s - %s\\right)x^3 + \\left(%s + %s\\right)x^2 + (%s - %s)x + (%s + %s)$\\\\
$= %sx^2 + %s$.\\\\
Thay $x = %s$ vào đa thức $C(x)$ thu gọn, ta được:\\\\
$C(%s) = %s \\cdot (%s)^2 + %s = %s \\cdot %s + %s = %s + %s = %s$.\\\\
Vậy giá trị của đa thức $C(x)$ tại $x = %s$ là $%s$.'''
                   % (latex(f3), latex(f2_a), c1, c0_a, latex(f3), latex(f2_b), c1, c0_b,
                      latex(f3), latex(f3), latex(f2_a), latex(f2_b), c1, c1, c0_a, c0_b,
                      latex(sum_f2), sum_c0,
                      x0, x0, latex(sum_f2), x0, sum_c0, latex(sum_f2), x0**2, sum_c0,
                      int(sum_f2 * (x0**2)), sum_c0, kq, x0, kq))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
