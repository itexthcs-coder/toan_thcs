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

def bt_dang4_p3_b2_c3_hh7(self):
    # Dạng 4: Xác định số đo góc để hai đường thẳng song song dựa vào quan hệ góc kề bù và so le trong
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_A1 = random.randint(35, 85)
        goc_B4 = 180 - goc_A1
        kq_str = str(goc_B4)
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (2,2);
\\coordinate (B) at (2.8,0);
\\coordinate (a1) at (0,2);
\\coordinate (a2) at (5,2);
\\coordinate (b1) at (0,0);
\\coordinate (b2) at (5,0);
\\coordinate (c1) at (1.6,3);
\\coordinate (c2) at (3.2,-1);
\\draw[line width=1pt] (a1) node[above right] {$a$} -- (a2);
\\draw[line width=1pt] (b1) node[below right] {$b$} -- (b2);
\\draw[line width=1pt] (c1) node[right] {$c$} -- (c2);
\\fill (A) circle (1pt) node[above right] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\node at (1.65,1.65) {$1$};
\\node at (1.65,2.35) {$2$};
\\node at (2.35,2.35) {$3$};
\\node at (2.35,1.65) {$4$};
\\node at (2.45,-0.35) {$1$};
\\node at (2.45,0.35) {$2$};
\\node at (3.15,0.35) {$3$};
\\node at (3.15,-0.35) {$4$};
\\end{tikzpicture}
\\end{center}''')

        noidungcauhoi = ('''Đường thẳng $c$ cắt hai đường thẳng $a$ và $b$ tại $A$ và $B$ tạo thành bốn góc đỉnh $A$ ($\\widehat{A_1}, \\widehat{A_2}, \\widehat{A_3}, \\widehat{A_4}$) và bốn góc đỉnh $B$ ($\\widehat{B_1}, \\widehat{B_2}, \\widehat{B_3}, \\widehat{B_4}$) được đánh số như hình vẽ. Biết $\\widehat{A_1} = %s^\\circ$, muốn $a // b$ thì góc $\\widehat{B_4}$ phải có số đo bằng bao nhiêu độ?
%s''' % (goc_A1, hinh_ve))
        
        loigiai = ('''Ta có bảng phân loại vị trí các cặp góc liên quan như sau:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
\\textbf{Cặp góc} & \textbf{Vị trí} & \textbf{Điều kiện khi $a // b$} \\\\
\\hline
$\\widehat{A_1}$ và $\\widehat{B_3}$ & So le trong & $\\widehat{B_3} = \\widehat{A_1}$ \\\\
\\hline
$\\widehat{B_3}$ và $\\widehat{B_4}$ & Hai góc kề bù & $\\widehat{B_3} + \\widehat{B_4} = 180^\\circ$ \\\\
\\hline
\\end{tabular}
\\end{center}\\\\
Để hai đường thẳng $a$ và $b$ song song với nhau thì cặp góc so le trong $\\widehat{A_1}$ và $\\widehat{B_3}$ phải bằng nhau:\\\\
$\\widehat{B_3} = \\widehat{A_1} = %s^\\circ$.\\\\
Mặt khác, $\\widehat{B_3}$ và $\\widehat{B_4}$ là hai góc kề bù nên:\\\\
$\\widehat{B_3} + \\widehat{B_4} = 180^\\circ$\\\\
$\\widehat{B_4} = 180^\\circ - \\widehat{B_3} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vậy góc $\\widehat{B_4}$ có số đo bằng $%s^\\circ$.''' % (goc_A1, goc_A1, goc_B4, goc_B4))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
