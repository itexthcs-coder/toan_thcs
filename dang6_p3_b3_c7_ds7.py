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

def bt_dang6_p3_b3_c7_ds7(self):
    # Dạng 6: Đồng nhất hệ số trong phép trừ hai đa thức chứa tham số a, b, c
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a_val = random.randint(4, 9)
        b_val = random.randint(2, 8)
        c_val = random.randint(2, 7)
        
        k3 = random.randint(2, 5)
        k2 = random.randint(2, 6)
        k1 = random.randint(2, 6)
        k0 = random.randint(1, 5)
        m0 = random.randint(2, 7)
        
        # (a*x^3 + k2*x^2 - b*x + k0) - (k3*x^3 - c*x^2 + k1*x - m0)
        r3 = a_val - k3
        r2 = k2 + c_val
        r1 = -b_val - k1 # số âm -> viết là - abs(r1)x
        r0 = k0 + m0
        
        kq = a_val + b_val + c_val
        
        noidungcauhoi = ('''Biết hiệu của hai đa thức $(ax^3 + %sx^2 - bx + %s) - (%sx^3 - cx^2 + %sx - %s)$ bằng đa thức $%sx^3 + %sx^2 - %sx + %s$ với mọi giá trị của $x$. Tính giá trị của biểu thức $T = a + b + c$.'''
                         % (k2, k0, k3, k1, m0, r3, r2, abs(r1), r0))
        
        loigiai = ('''Thực hiện phép trừ hai đa thức ở vế trái:\\\\
$(ax^3 + %sx^2 - bx + %s) - (%sx^3 - cx^2 + %sx - %s)$\\\\
$= ax^3 + %sx^2 - bx + %s - %sx^3 + cx^2 - %sx + %s$\\\\
$= (a - %s)x^3 + (%s + c)x^2 + (-b - %s)x + (%s + %s)$\\\\
$= (a - %s)x^3 + (c + %s)x^2 - (b + %s)x + %s$.\\\\
Đồng nhất các hệ số của hạng tử cùng bậc với đa thức $%sx^3 + %sx^2 - %sx + %s$, ta được:\\\\
- Hệ số của $x^3$: $a - %s = %s \\Rightarrow a = %s$.\\\\
- Hệ số của $x^2$: $c + %s = %s \\Rightarrow c = %s$.\\\\
- Hệ số của $x$: $b + %s = %s \\Rightarrow b = %s$.\\\\
Vậy giá trị của biểu thức $T$ là: $T = a + b + c = %s + %s + %s = %s$.'''
                   % (k2, k0, k3, k1, m0,
                      k2, k0, k3, k1, m0,
                      k3, k2, k1, k0, m0,
                      k3, k2, k1, r0,
                      r3, r2, abs(r1), r0,
                      k3, r3, a_val,
                      k2, r2, c_val,
                      k1, abs(r1), b_val,
                      a_val, b_val, c_val, kq))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
