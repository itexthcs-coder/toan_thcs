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

def bt_dang13_p3_b3_c7_ds7(self):
    # Dạng 13: Cộng hai đa thức hệ số thập phân và tìm nghiệm dương của đa thức tổng
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a3_int = random.randint(15, 45) # 1,5 đến 4,5
        c1_int = random.randint(11, 35) # 1,1 đến 3,5
        
        # S(x) = p2 * x^2 - p2 * r^2 = p2*(x^2 - r^2)
        p2_choices = [Decimal('0.2'), Decimal('0.4'), Decimal('0.5'), Decimal('0.8')]
        p2 = random.choice(p2_choices)
        r_ans = random.randint(2, 8)
        
        b2_a = Decimal('4.0')
        b2_b = p2 - b2_a # số âm
        
        q0 = p2 * Decimal(r_ans ** 2) # giá trị dương
        d0_a = Decimal('6.0')
        d0_b = -q0 - d0_a
        
        str_a3 = str(Decimal(a3_int)/10).replace('.', ',')
        str_c1 = str(Decimal(c1_int)/10).replace('.', ',')
        str_b2_a = str(b2_a).replace('.', ',')
        str_abs_b2_b = str(abs(b2_b)).replace('.', ',')
        str_d0_a = str(d0_a).replace('.', ',')
        str_abs_d0_b = str(abs(d0_b)).replace('.', ',')
        str_p2 = str(p2).replace('.', ',')
        str_q0 = str(q0).replace('.', ',')
        
        noidungcauhoi = ('''Cho hai đa thức $A(x) = -%sx^3 + %sx^2 - %sx + %s$ và $B(x) = %sx^3 - %sx^2 + %sx - %s$. Tìm nghiệm dương của đa thức $S(x) = A(x) + B(x)$.'''
                         % (str_a3, str_b2_a, str_c1, str_d0_a,
                            str_a3, str_abs_b2_b, str_c1, str_abs_d0_b))
        
        loigiai = ('''Ta thực hiện phép cộng hai đa thức $A(x)$ và $B(x)$:\\\\
$S(x) = A(x) + B(x)$\\\\
$= (-%sx^3 + %sx^2 - %sx + %s) + (%sx^3 - %sx^2 + %sx - %s)$\\\\
$= (-%s + %s)x^3 + (%s - %s)x^2 + (-%s + %s)x + (%s - %s)$\\\\
$= %sx^2 - %s$.\\\\
Cho $S(x) = 0$, ta được:\\\\
$%sx^2 - %s = 0 \\Leftrightarrow %sx^2 = %s \\Leftrightarrow x^2 = %s : %s = %s$.\\\\
Suy ra $x = %s$ hoặc $x = -%s$.\\\\
Vậy nghiệm dương của đa thức $S(x)$ là $x = %s$.'''
                   % (str_a3, str_b2_a, str_c1, str_d0_a,
                      str_a3, str_abs_b2_b, str_c1, str_abs_d0_b,
                      str_a3, str_a3, str_b2_a, str_abs_b2_b, str_c1, str_c1, str_d0_a, str_abs_d0_b,
                      str_p2, str_q0,
                      str_p2, str_q0, str_p2, str_q0, str_q0, str_p2, r_ans**2,
                      r_ans, r_ans, r_ans))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(r_ans)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
