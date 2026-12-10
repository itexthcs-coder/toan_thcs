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

def bt_dang5_p3_b3_c7_ds7(self):
    # Dạng 5: Tính giá trị của biểu thức m*P(x) + n*Q(x) với Q(x) = -P(x)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        c5 = random.choice([1, 2, 3])
        c4 = random.choice([-4, -3, -2, 2, 3, 4])
        c3 = random.choice([-5, -3, -2, 2, 3, 5])
        c2 = random.choice([-6, -4, -2, 2, 4, 6])
        c1 = random.choice([-7, -5, -3, 3, 5, 7])
        c0 = random.choice([-9, -8, -6, -4, 4, 6, 8, 9])
        
        p_at_1 = c5 + c4 + c3 + c2 + c1 + c0
        kq = p_at_1 # vì R(x) = 2P(x) + Q(x) = 2P(x) - P(x) = P(x)
        
        def fmt_term(coef, power, first=False):
            if coef == 0:
                return ''
            sign = '' if first else ('+ ' if coef > 0 else '- ')
            if first and coef < 0:
                sign = '-'
            ac = abs(coef)
            if power == 0:
                return '%s%s' % (sign, ac)
            var = 'x' if power == 1 else 'x^%s' % power
            c_str = '' if ac == 1 else str(ac)
            return '%s%s%s' % (sign, c_str, var)
            
        poly_p = ' '.join([
            fmt_term(c5, 5, True),
            fmt_term(c4, 4),
            fmt_term(c3, 3),
            fmt_term(c2, 2),
            fmt_term(c1, 1),
            fmt_term(c0, 0)
        ])
        
        poly_q = ' '.join([
            fmt_term(-c5, 5, True),
            fmt_term(-c4, 4),
            fmt_term(-c3, 3),
            fmt_term(-c2, 2),
            fmt_term(-c1, 1),
            fmt_term(-c0, 0)
        ])
        
        noidungcauhoi = ('''Cho hai đa thức $P(x) = %s$ và $Q(x) = %s$. Tính giá trị của đa thức $R(x) = 2P(x) + Q(x)$ tại $x = 1$.'''
                         % (poly_p, poly_q))
        
        loigiai = ('''Quan sát các hệ số của hai đa thức $P(x)$ và $Q(x)$, ta thấy từng cặp hạng tử cùng bậc của chúng có hệ số đối nhau, do đó $Q(x) = -P(x)$ (tức là $P(x) + Q(x) = 0$).\\\\
Ta biến đổi đa thức $R(x)$ bằng tính chất kết hợp của phép cộng đa thức:\\\\
$R(x) = 2P(x) + Q(x) = P(x) + P(x) + Q(x) = P(x) + [P(x) + Q(x)] = P(x) + 0 = P(x)$.\\\\
Thay $x = 1$ vào đa thức $R(x) = P(x)$, ta được:\\\\
$R(1) = P(1) = (%s) + (%s) + (%s) + (%s) + (%s) + (%s) = %s$.\\\\
Vậy giá trị của đa thức $R(x)$ tại $x = 1$ là $%s$.'''
                   % (c5, c4, c3, c2, c1, c0, kq, kq))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
