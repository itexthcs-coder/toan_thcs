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

def bt_dang4_p3_b3_c7_ds7(self):
    # Dạng 4: Cộng ba đa thức tạo thành đa thức hằng nhận nghiệm cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a3 = random.randint(2, 6)
        b3 = random.randint(1, 5)
        c3 = -(a3 + b3)
        
        a2 = random.randint(-6, -2)
        b2 = random.randint(3, 8)
        c2 = -(a2 + b2)
        
        a1 = random.randint(2, 7)
        b1 = random.randint(-5, -1)
        c1 = -(a1 + b1)
        
        d0 = random.randint(-9, -2)
        e0 = random.randint(4, 12)
        k_val = -(d0 + e0)
        
        nam = random.choice([2025, 2026, 2027, 2030])
        
        s_b2 = '+ %sx^2' % b2 if b2 > 0 else '- %sx^2' % abs(b2)
        s_c2 = '+ %sx^2' % c2 if c2 > 0 else '- %sx^2' % abs(c2)
        s_c1 = '+ %sx' % c1 if c1 > 0 else '- %sx' % abs(c1)
        
        noidungcauhoi = ('''Cho ba đa thức $f(x) = %sx^3 %sx^2 + %sx %s$, $g(x) = %sx^3 %s - %sx + %s$ và $h(x) = %sx^3 %s %s + k$. Biết đa thức $M(x) = f(x) + g(x) + h(x)$ nhận $x = %s$ làm nghiệm. Tìm giá trị của $k$.'''
                         % (a3, a2, a1, d0, b3, s_b2, abs(b1), e0, c3, s_c2, s_c1, nam))
        
        loigiai = ('''Ta thực hiện phép cộng ba đa thức $f(x)$, $g(x)$ và $h(x)$ bằng cách nhóm các hạng tử cùng bậc:\\\\
$M(x) = f(x) + g(x) + h(x)$\\\\
$= (%s + %s + (%s))x^3 + (%s + %s + (%s))x^2 + (%s + (%s) + (%s))x + (%s + %s + k)$\\\\
$= 0x^3 + 0x^2 + 0x + (%s + k) = %s + k$.\\\\
Vì đa thức $M(x)$ nhận $x = %s$ làm nghiệm nên $M(%s) = 0$, suy ra:\\\\
$%s + k = 0 \\Rightarrow k = %s$.\\\\
Vậy giá trị cần tìm là $k = %s$.'''
                   % (a3, b3, c3, a2, b2, c2, a1, b1, c1, d0, e0,
                      d0 + e0, d0 + e0, nam, nam, d0 + e0, k_val, k_val))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(k_val)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
