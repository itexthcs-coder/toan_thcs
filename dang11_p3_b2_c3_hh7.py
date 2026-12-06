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

def bt_dang11_p3_b2_c3_hh7(self):
    # Dạng 11: Tìm x dựa vào tỉ số của cặp góc đồng vị bằng 1
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            a1 = random.randint(2, 6)
            a2 = random.randint(1, 5)
            if a1 != a2:
                x_val = random.randint(6, 20)
                b1 = random.randint(1, 20)
                tu_so = a1 * x_val + b1
                b2 = tu_so - a2 * x_val
                if b2 > 0:
                    break
        
        goc_chung = random.randint(50, 75)
        if a1 > a2:
            he_so_x = a1 - a2
            hang_so = b2 - b1
            buoc_chuyen = '%sx - %sx = %s - %s' % (a1, a2, b2, b1)
        else:
            he_so_x = a2 - a1
            hang_so = b1 - b2
            buoc_chuyen = '%sx - %sx = %s - %s' % (a2, a1, b1, b2)
            
        kq_str = str(x_val)
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (2.8,2);
\\coordinate (B) at (1.8,0);
\\coordinate (x1) at (0,2);
\\coordinate (x2) at (5,2);
\\coordinate (y1) at (0,0);
\\coordinate (y2) at (5,0);
\\coordinate (z1) at (3.3,3);
\\coordinate (z2) at (1.3,-1);
\\draw[line width=1pt] (x1) node[above right] {$x'$} -- (x2) node[above left] {$x$};
\\draw[line width=1pt] (y1) node[below right] {$y'$} -- (y2) node[below left] {$y$};
\\draw[line width=1pt] (z1) node[right] {$z$} -- (z2) node[left] {$z'$};
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[below right] {$B$};
\\end{tikzpicture}
\\end{center}''')

        noidungcauhoi = ('''Cho hai đường thẳng $xx'$ và $yy'$ bị cắt bởi đường thẳng $zz'$ lần lượt tại $A$ và $B$ như hình vẽ. Biết cặp góc đồng vị $\\widehat{xAz}$ và $\\widehat{yBz}$ thỏa mãn tỉ số $\\dfrac{\\widehat{xAz}}{\\widehat{yBz}} = \\dfrac{%sx + %s}{%sx + %s}$ và $\\widehat{xAz} = %s^\\circ$. Tìm giá trị của $x$ để $xx' // yy'$.
%s''' % (a1, b1, a2, b2, goc_chung, hinh_ve))
        
        loigiai = ('''Để hai đường thẳng $xx'$ và $yy'$ song song với nhau ($xx' // yy'$) thì cặp góc đồng vị $\\widehat{xAz}$ và $\\widehat{yBz}$ phải bằng nhau:\\\\
$\\widehat{xAz} = \\widehat{yBz} = %s^\\circ$.\\\\
Khi đó, tỉ số của hai góc này bằng $1$, tức là:\\\\
$\\dfrac{\\widehat{xAz}}{\\widehat{yBz}} = 1 \\Rightarrow \\dfrac{%sx + %s}{%sx + %s} = 1$.\\\\
Suy ra tử số và mẫu số bằng nhau:\\\\
$%sx + %s = %sx + %s$\\\\
$%s$\\\\
$%sx = %s$\\\\
$x = %s$.\\\\
Vậy giá trị cần tìm là $x = %s$.''' % (goc_chung, a1, b1, a2, b2, a1, b1, a2, b2, buoc_chuyen, he_so_x, hang_so, kq_str, kq_str))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
