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

def bt_dang14_p3_b3_c7_ds7(self):
    # Dạng 14: Tìm hiệu tham số m - n để hiệu hai đa thức nhận x = 1 làm nghiệm
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        u3 = random.randint(1, 4)
        v3 = u3 + random.randint(1, 3) # u3 - v3 < 0
        v2 = random.randint(2, 6)
        u1 = random.randint(2, 7)
        u0 = random.randint(1, 5)
        v0 = random.randint(2, 8)
        
        # U(x) - V(x) = (u3 - v3)x^3 + (m + v2)x^2 + (-u1 - n)x + (u0 + v0)
        # Tại x = 1: (u3 - v3) + m + v2 - u1 - n + u0 + v0 = 0
        # => m - n = -(u3 - v3 + v2 - u1 + u0 + v0)
        const_sum = (u3 - v3) + v2 - u1 + (u0 + v0)
        kq = -const_sum
        
        s_u3 = 'x^3' if u3 == 1 else '%sx^3' % u3
        
        noidungcauhoi = ('''Cho hai đa thức $U(x) = %s + mx^2 - %sx + %s$ và $V(x) = %sx^3 - %sx^2 + nx - %s$. Tìm giá trị của $m - n$ để đa thức hiệu $U(x) - V(x)$ nhận $x = 1$ làm nghiệm.'''
                         % (s_u3, u1, u0, v3, v2, v0))
        
        loigiai = ('''Ta tính đa thức hiệu $W(x) = U(x) - V(x)$:\\\\
$W(x) = (%s + mx^2 - %sx + %s) - (%sx^3 - %sx^2 + nx - %s)$\\\\
$= %s + mx^2 - %sx + %s - %sx^3 + %sx^2 - nx + %s$\\\\
$= (%s - %s)x^3 + (m + %s)x^2 + (-%s - n)x + (%s + %s)$\\\\
$= %sx^3 + (m + %s)x^2 - (n + %s)x + %s$.\\\\
Vì đa thức $W(x)$ nhận $x = 1$ làm nghiệm nên $W(1) = 0$, do đó:\\\\
$%s \\cdot 1^3 + (m + %s) \\cdot 1^2 - (n + %s) \\cdot 1 + %s = 0$\\\\
$\\Leftrightarrow %s + m + %s - n - %s + %s = 0$\\\\
$\\Leftrightarrow m - n + (%s) = 0 \\Leftrightarrow m - n = %s$.\\\\
Vậy giá trị cần tìm là $m - n = %s$.'''
                   % (s_u3, u1, u0, v3, v2, v0,
                      s_u3, u1, u0, v3, v2, v0,
                      u3, v3, v2, u1, u0, v0,
                      u3 - v3, v2, u1, u0 + v0,
                      u3 - v3, v2, u1, u0 + v0,
                      u3 - v3, v2, u1, u0 + v0,
                      const_sum, kq, kq))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
