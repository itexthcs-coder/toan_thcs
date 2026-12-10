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

def bt_dang12_p3_b3_c7_ds7(self):
    # Dạng 12: Xác định P(x) = ax^2 + bx + c từ P(0) và hiệu P(x) - P(x-1)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a_val = random.randint(1, 4)
        b_val = random.randint(1, 5)
        c_val = random.randint(-6, 6)
        x_eval = random.randint(3, 7)
        
        # P(x) - P(x-1) = a*(2x - 1) + b = 2a*x + (b - a)
        m1 = 2 * a_val
        m0 = b_val - a_val
        s_m0 = '+ %s' % m0 if m0 > 0 else ('- %s' % abs(m0) if m0 < 0 else '')
        
        kq = a_val * (x_eval ** 2) + b_val * x_eval + c_val
        
        s_c = '+ %s' % c_val if c_val > 0 else ('- %s' % abs(c_val) if c_val < 0 else '')
        s_a = 'x^2' if a_val == 1 else '%sx^2' % a_val
        s_b = 'x' if b_val == 1 else '%sx' % b_val
        
        noidungcauhoi = ('''Cho đa thức bậc hai $P(x) = ax^2 + bx + c$. Biết $P(0) = %s$ và hiệu $P(x) - P(x - 1) = %sx %s$ với mọi giá trị của $x$. Tính giá trị của $P(%s)$.'''
                         % (c_val, m1, s_m0, x_eval))
        
        loigiai = ('''Ta có $P(0) = a \\cdot 0^2 + b \\cdot 0 + c = c$, suy ra $c = %s$.\\\\
Tính đa thức $P(x - 1)$:\\\\
$P(x - 1) = a(x - 1)^2 + b(x - 1) + c = a(x^2 - 2x + 1) + bx - b + c = ax^2 + (b - 2a)x + (a - b + c)$.\\\\
Thực hiện phép trừ đa thức $P(x) - P(x - 1)$:\\\\
$P(x) - P(x - 1) = (ax^2 + bx + c) - [ax^2 + (b - 2a)x + (a - b + c)] = 2ax + (b - a)$.\\\\
Đồng nhất với đa thức $%sx %s$, ta được:\\\\
- Hệ số của $x$: $2a = %s \\Rightarrow a = %s$.\\\\
- Hệ số tự do: $b - a = %s \\Rightarrow b = %s + %s = %s$.\\\\
Do đó $P(x) = %s + %s %s$.\\\\
Thay $x = %s$ vào $P(x)$, ta được: $P(%s) = %s \\cdot %s^2 + %s \\cdot %s + (%s) = %s$.'''
                   % (c_val, m1, s_m0,
                      m1, a_val,
                      m0, m0, a_val, b_val,
                      s_a, s_b, s_c,
                      x_eval, x_eval, a_val, x_eval, b_val, x_eval, c_val, kq))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
