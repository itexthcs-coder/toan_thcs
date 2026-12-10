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

def bt_dang1_p3_b3_c7_ds7(self):
    # Dạng 1: Tìm tham số m, n để tổng hai đa thức triệt tiêu các hạng tử bậc cao
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a4 = random.choice([i for i in range(-9, 10) if i != 0])
        b3 = random.choice([i for i in range(-9, 10) if i != 0])
        c2 = random.choice([i for i in range(2, 10)])
        d1 = random.choice([i for i in range(2, 10)])
        e0 = random.choice([i for i in range(1, 10)])
        f0 = random.choice([i for i in range(-15, -1)])
        
        m_val = -a4
        n_val = -b3
        kq = m_val - n_val
        
        s_b3 = '+ %sx^3' % b3 if b3 > 0 else '- %sx^3' % abs(b3)
        s_a4 = '%sx^4' % a4 if a4 not in [1, -1] else ('x^4' if a4 == 1 else '-x^4')
        s_f0 = '+ %s' % f0 if f0 > 0 else '- %s' % abs(f0)
        
        noidungcauhoi = ('''Cho hai đa thức $P(x) = mx^4 %s + %sx^2 - %sx + %s$ và $Q(x) = %s + nx^3 - %sx^2 + %sx %s$. Biết rằng tổng $P(x) + Q(x)$ là một đa thức có bậc bằng $0$. Tính giá trị của biểu thức $m - n$.'''
                         % (s_b3, c2, d1, e0, s_a4, c2, d1, s_f0))
        
        c0_sum = e0 + f0
        loigiai = ('''Ta thực hiện phép cộng hai đa thức $P(x)$ và $Q(x)$ bằng cách nhóm các hạng tử cùng bậc:\\\\
$P(x) + Q(x) = \\left(mx^4 %s + %sx^2 - %sx + %s\\right) + \\left(%s + nx^3 - %sx^2 + %sx %s\\right)$\\\\
$= (m + (%s))x^4 + (%s + n)x^3 + (%s - %s)x^2 + (-%s + %s)x + (%s + (%s))$\\\\
$= (m + (%s))x^4 + (n + (%s))x^3 + (%s)$.\\\\
Để tổng $P(x) + Q(x)$ là một đa thức có bậc bằng $0$ (tức là đa thức hằng khác $0$) thì hệ số của $x^4$ và $x^3$ đều phải bằng $0$:\\\\
- Hệ số của $x^4$ bằng $0$: $m + (%s) = 0 \\Rightarrow m = %s$.\\\\
- Hệ số của $x^3$ bằng $0$: $n + (%s) = 0 \\Rightarrow n = %s$.\\\\
Khi đó $P(x) + Q(x) = %s \\neq 0$ (thỏa mãn đa thức bậc $0$).\\\\
Vậy giá trị của biểu thức cần tìm là: $m - n = %s - (%s) = %s$.'''
                   % (s_b3, c2, d1, e0, s_a4, c2, d1, s_f0,
                      a4, b3, c2, c2, d1, d1, e0, f0,
                      a4, b3, c0_sum,
                      a4, m_val, b3, n_val, c0_sum, m_val, n_val, kq))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
