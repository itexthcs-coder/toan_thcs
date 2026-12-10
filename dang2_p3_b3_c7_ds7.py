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

def bt_dang2_p3_b3_c7_ds7(self):
    # Dạng 2: Tìm tham số biết tổng các hệ số của đa thức tổng bằng giá trị cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        c3 = random.choice([i for i in range(-6, 7) if i != 0])
        c2 = random.choice([i for i in range(-9, 10) if i != 0])
        c1 = random.choice([2, 3, 4, 5, 6, 7, 8])
        c0 = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        d0 = random.choice([2, 3, 4, 5, 6, 7, 8])
        tong_hs = random.randint(8, 25)
        
        # B(x) = A(x) + (ax^2 - c1*x + d0) = c3*x^3 + (c2 + a)x^2 + (c0 + d0)
        # B(1) = c3 + c2 + a + c0 + d0 = tong_hs
        a_val = tong_hs - (c3 + c2 + c0 + d0)
        
        s_c3 = '%sx^3' % c3 if c3 not in [1, -1] else ('x^3' if c3 == 1 else '-x^3')
        s_c2 = '+ %sx^2' % c2 if c2 > 0 else '- %sx^2' % abs(c2)
        s_c0 = '+ %s' % c0 if c0 > 0 else '- %s' % abs(c0)
        
        noidungcauhoi = ('''Cho đa thức $A(x) = %s %s + %sx %s$. Tìm giá trị của tham số $a$ để đa thức $B(x) = A(x) + (ax^2 - %sx + %s)$ có tổng các hệ số bằng $%s$.'''
                         % (s_c3, s_c2, c1, s_c0, c1, d0, tong_hs))
        
        c0_new = c0 + d0
        s_c0_new = '+ %s' % c0_new if c0_new > 0 else ('- %s' % abs(c0_new) if c0_new < 0 else '')
        
        loigiai = ('''Ta thực hiện phép cộng để thu gọn đa thức $B(x)$:\\\\
$B(x) = \\left(%s %s + %sx %s\\right) + (ax^2 - %sx + %s)$\\\\
$= %s + (%s + a)x^2 + (%sx - %sx) + (%s + %s)$\\\\
$= %s + (a + (%s))x^2 %s$.\\\\
Tổng các hệ số của đa thức $B(x)$ chính là giá trị của $B(x)$ tại $x = 1$:\\\\
$B(1) = %s + (a + (%s)) + (%s) = a + (%s)$.\\\\
Theo đề bài, tổng các hệ số của $B(x)$ bằng $%s$ nên ta có:\\\\
$a + (%s) = %s \\Rightarrow a = %s - (%s) = %s$.\\\\
Vậy giá trị tham số cần tìm là $a = %s$.'''
                   % (s_c3, s_c2, c1, s_c0, c1, d0,
                      s_c3, c2, c1, c1, c0, d0,
                      s_c3, c2, s_c0_new,
                      c3, c2, c0_new, c3 + c2 + c0_new,
                      tong_hs,
                      c3 + c2 + c0_new, tong_hs, tong_hs, c3 + c2 + c0_new, a_val,
                      a_val))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(a_val)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
