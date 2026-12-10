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

def bt_dang9_p3_b3_c7_ds7(self):
    # Dạng 9: Tính D(-k) + D(k) với D(x) = P(x) - Q(x)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a4 = random.randint(1, 5)
        b2 = random.randint(2, 7)
        c3 = random.choice([-4, -3, -2, 2, 3, 4])
        d0_p = random.randint(3, 9)
        d0_q = random.randint(-8, -2)
        
        # D(x) = P(x) - Q(x) = -c3*x^3 + (d0_p - d0_q)
        # D(-k) + D(k) = 2 * (d0_p - d0_q)
        k_val = random.randint(2, 6)
        r0 = d0_p - d0_q
        kq = 2 * r0
        
        s_a4 = 'x^4' if a4 == 1 else '%sx^4' % a4
        s_c3 = '+ %sx^3' % c3 if c3 > 0 else '- %sx^3' % abs(c3)
        s_mc3 = '%sx^3' % (-c3) if -c3 not in [1, -1] else ('x^3' if -c3 == 1 else '-x^3')
        
        noidungcauhoi = ('''Cho hai đa thức $P(x) = %s - %sx^2 + %s$ và $Q(x) = %s %s - %sx^2 - %s$. Gọi $D(x) = P(x) - Q(x)$. Tính giá trị của biểu thức $D(-%s) + D(%s)$.'''
                         % (s_a4, b2, d0_p, s_a4, s_c3, b2, abs(d0_q), k_val, k_val))
        
        d_neg = (-c3) * ((-k_val) ** 3) + r0
        d_pos = (-c3) * (k_val ** 3) + r0
        
        loigiai = ('''Ta tính đa thức hiệu $D(x) = P(x) - Q(x)$:\\\\
$D(x) = (%s - %sx^2 + %s) - (%s %s - %sx^2 - %s)$\\\\
$= %s - %sx^2 + %s - %s + %s + %sx^2 + %s$\\\\
$= (%s - %s) + %s + (-%sx^2 + %sx^2) + (%s + %s)$\\\\
$= %s + %s$.\\\\
Thay $x = -%s$ và $x = %s$ vào đa thức $D(x)$, ta có:\\\\
- $D(-%s) = %s \\cdot (-%s)^3 + %s = %s$.\\\\
- $D(%s) = %s \\cdot %s^3 + %s = %s$.\\\\
Vậy $D(-%s) + D(%s) = %s + (%s) = %s$.'''
                   % (s_a4, b2, d0_p, s_a4, s_c3, b2, abs(d0_q),
                      s_a4, b2, d0_p, s_a4, s_mc3, b2, abs(d0_q),
                      s_a4, s_a4, s_mc3, b2, b2, d0_p, abs(d0_q),
                      s_mc3, r0,
                      k_val, k_val,
                      k_val, -c3, k_val, r0, d_neg,
                      k_val, -c3, k_val, r0, d_pos,
                      k_val, k_val, d_neg, d_pos, kq))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
