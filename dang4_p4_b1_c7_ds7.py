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

def fmt_num(val):
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        return str(round(val, 6)).replace('.', ',')
    if isinstance(val, Decimal):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val).replace('.', ',')

def bt_dang4_p4_b1_c7_ds7(self):
    # Dạng 4: Tính giá trị của biểu thức tại giá trị biến thỏa mãn điều kiện giá trị tuyệt đối
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        k = random.randint(1, 5)
        r = random.randint(2, 6)
        x1 = k + r
        x2 = k - r
        while x2 == 0 or x1 == 0:
            k = random.randint(1, 5)
            r = random.randint(2, 6)
            x1 = k + r
            x2 = k - r
            
        a = random.choice([2, 3, 4])
        b = random.choice([2, 3, 4, 5])
        c = random.randint(1, 9)
        
        d1 = a * (x1 ** 2) - b * x1 + c
        d2 = a * (x2 ** 2) - b * x2 + c
        
        noidungcauhoi = ('Tính giá trị của biểu thức $D = %sx^2 - %sx + %s$ tại các giá trị của $x$ thỏa mãn $|x - %s| = %s$.'
                         % (a, b, c, k, r))
                         
        sign_2 = '+' if x2 < 0 else '-'
        loigiai = ('Ta có $|x - %s| = %s$ suy ra hai trường hợp:\\\\ '
                   'Trường hợp $1$: $x - %s = %s \\Rightarrow x = %s + %s = %s$.\\\\ '
                   'Trường hợp $2$: $x - %s = -%s \\Rightarrow x = -%s + %s = %s$.\n'
                   '\\begin{enumEX}[$\\bullet$]{1}\n'
                   '\\item Thay $x = %s$ vào biểu thức $D$, ta được:\\\\ '
                   '$D = %s \\cdot %s^2 - %s \\cdot %s + %s = %s - %s + %s = %s$.\n'
                   '\\item Thay $x = %s$ vào biểu thức $D$, ta được:\\\\ '
                   '$D = %s \\cdot (%s)^2 - %s \\cdot (%s) + %s = %s %s %s + %s = %s$.\n'
                   '\\end{enumEX}\n'
                   'Vậy $D = %s$ khi $x = %s$ và $D = %s$ khi $x = %s$.'
                   % (k, r,
                      k, r, r, k, x1,
                      k, r, r, k, x2,
                      x1, a, x1, b, x1, c, a * (x1**2), b * x1, c, d1,
                      x2, a, x2, b, x2, c, a * (x2**2), sign_2, b * abs(x2), c, d2,
                      d1, x1, d2, x2))
                      
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
