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

def bt_dang15_p3_b3_c7_ds7(self):
    # Dạng 15: Tìm hai đa thức P(x), Q(x) từ hai đẳng thức và tìm hệ số của P(x) - Q(x)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # P(x) = p2*x^2 + p1*x + p0; Q(x) = q2*x^2 + q1*x + q0
        p2 = random.randint(2, 5)
        p1 = random.randint(3, 8)
        p0 = random.randint(-6, -1)
        
        q2 = random.randint(1, 3)
        q1 = random.randint(2, 7)
        q0 = random.randint(-8, -2)
        
        # (a2*x^2 - a1*x + a0) + P(x) = (a2+p2)*x^2 + (p1-a1)*x + (a0+p0)
        a2 = random.randint(1, 3)
        a1 = random.randint(1, p1 - 1)
        a0 = random.randint(abs(p0) + 1, 9)
        
        # Q(x) - (b2*x^2 + b1*x - b0) = (q2-b2)*x^2 + (q1-b1)*x + (q0+b0)
        b2 = q2 + random.randint(1, 3) # q2 - b2 < 0
        b1 = random.randint(1, q1 - 1)
        b0 = abs(q0) + random.randint(1, 5)
        
        kq = p1 - q1 # hệ số của x trong P(x) - Q(x)
        
        s_a2 = 'x^2' if a2 == 1 else '%sx^2' % a2
        
        noidungcauhoi = ('''Cho đa thức $P(x)$ thỏa mãn $(%s - %sx + %s) + P(x) = %sx^2 + %sx + %s$ và đa thức $Q(x)$ thỏa mãn $Q(x) - (%sx^2 + %sx - %s) = %sx^2 + %sx + %s$. Tìm hệ số của hạng tử bậc nhất của đa thức $P(x) - Q(x)$.'''
                         % (s_a2, a1, a0, a2 + p2, p1 - a1, a0 + p0,
                            b2, b1, b0, q2 - b2, q1 - b1, q0 + b0))
        
        loigiai = ('''Từ đẳng thức thứ nhất, ta tìm được đa thức $P(x)$:\\\\
$P(x) = (%sx^2 + %sx + %s) - (%s - %sx + %s)$\\\\
$= %sx^2 + %sx + %s - %s + %sx - %s = %sx^2 + %sx %s$.\\\\
Từ đẳng thức thứ hai, ta tìm được đa thức $Q(x)$:\\\\
$Q(x) = (%sx^2 + %sx + %s) + (%sx^2 + %sx - %s)$\\\\
$= %sx^2 + %sx + %s + %sx^2 + %sx - %s = %sx^2 + %sx %s$.\\\\
Thực hiện phép trừ đa thức $P(x) - Q(x)$:\\\\
$P(x) - Q(x) = (%sx^2 + %sx %s) - (%sx^2 + %sx %s)$\\\\
$= (%s - %s)x^2 + (%s - %s)x + [%s - (%s)] = %sx^2 + (%s)x + %s$.\\\\
Vậy hệ số của hạng tử bậc nhất (hệ số của $x$) trong đa thức $P(x) - Q(x)$ là $%s$.'''
                   % (a2 + p2, p1 - a1, a0 + p0, s_a2, a1, a0,
                      a2 + p2, p1 - a1, a0 + p0, s_a2, a1, a0, p2, p1, p0,
                      q2 - b2, q1 - b1, q0 + b0, b2, b1, b0,
                      q2 - b2, q1 - b1, q0 + b0, b2, b1, b0, q2, q1, q0,
                      p2, p1, p0, q2, q1, q0,
                      p2, q2, p1, q1, p0, q0, p2 - q2, kq, p0 - q0, kq))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
