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

def bt_dang8_p3_b3_c7_ds7(self):
    # Dạng 8: Tìm đa thức M(x) từ phép trừ và tính tổng các nghiệm của M(x)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a3 = random.randint(2, 7)
        a2 = random.randint(2, 5)
        b2 = a2 + random.randint(2, 5) # hiệu hệ số x^2 là p > 0
        p = b2 - a2
        
        r = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]) # nghiệm thứ hai khác 0
        # M(x) = p*x^2 - p*r*x = p*x*(x - r) -> tổng 2 nghiệm là 0 + r = r
        b1 = random.randint(2, 6)
        a1 = b1 + p * r # hiệu (-b1) - (-a1) = a1 - b1 = p*r? Cần M(x) = p*x^2 - p*r*x
        # M(x) - (a3*x^3 - a2*x^2 + a1*x - c0) = -a3*x^3 + (b2 - a2)*x^2 + (-p*r - a1)*x + c0
        rhs1 = -p * r - a1
        c0 = random.randint(2, 8)
        
        s_rhs1 = '+ %sx' % rhs1 if rhs1 > 0 else '- %sx' % abs(rhs1)
        s_pr = '- %sx' % (p * r) if p * r > 0 else '+ %sx' % abs(p * r)
        s_fac = 'x - %s' % r if r > 0 else 'x + %s' % abs(r)
        
        noidungcauhoi = ('''Cho đa thức $M(x)$ thỏa mãn:\\\\
$M(x) - (%sx^3 - %sx^2 + %sx - %s) = -%sx^3 + %sx^2 %s + %s$.\\\\
Tính tổng tất cả các nghiệm của đa thức $M(x)$.'''
                         % (a3, a2, a1, c0, a3, b2 - a2, s_rhs1, c0))
        
        loigiai = ('''Áp dụng quy tắc chuyển vế đối với đa thức, ta tìm được $M(x)$:\\\\
$M(x) = (-%sx^3 + %sx^2 %s + %s) + (%sx^3 - %sx^2 + %sx - %s)$\\\\
$= (-%sx^3 + %sx^3) + (%sx^2 - %sx^2) + (%sx + %sx) + (%s - %s)$\\\\
$= %sx^2 %s$.\\\\
Để tìm nghiệm của đa thức $M(x)$, ta cho $M(x) = 0$:\\\\
$%sx^2 %s = 0 \\Leftrightarrow %sx(%s) = 0$.\\\\
Suy ra $x = 0$ hoặc $%s = 0 \\Leftrightarrow x = %s$.\\\\
Vậy đa thức $M(x)$ có hai nghiệm là $x = 0$ và $x = %s$, tổng các nghiệm bằng $0 + (%s) = %s$.'''
                   % (a3, b2 - a2, s_rhs1, c0, a3, a2, a1, c0,
                      a3, a3, b2 - a2, a2, rhs1, a1, c0, c0,
                      p, s_pr,
                      p, s_pr, p, s_fac,
                      s_fac, r,
                      r, r, r))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(r)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
