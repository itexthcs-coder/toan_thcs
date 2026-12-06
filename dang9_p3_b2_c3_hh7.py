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

def bt_dang9_p3_b2_c3_hh7(self):
    # Dạng 9: Bài toán tìm số đo góc dựa vào hiệu giữa góc kề bù và góc so le trong
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        hieu = random.choice([24, 32, 36, 40, 44, 48, 52, 56, 64, 72])
        goc_nho = (180 - hieu) // 2
        goc_lon = 180 - goc_nho
        kq_str = str(goc_nho)
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (M) at (2,2);
\\coordinate (N) at (2.8,0);
\\coordinate (a1) at (0,2);
\\coordinate (a2) at (5,2);
\\coordinate (b1) at (0,0);
\\coordinate (b2) at (5,0);
\\coordinate (c1) at (1.6,3);
\\coordinate (c2) at (3.2,-1);
\\draw[line width=1pt] (a1) node[above right] {$a$} -- (a2);
\\draw[line width=1pt] (b1) node[below right] {$b$} -- (b2);
\\draw[line width=1pt] (c1) node[right] {$c$} -- (c2);
\\fill (M) circle (1pt) node[above right] {$M$};
\\fill (N) circle (1pt) node[below left] {$N$};
\\node at (1.65,1.65) {$1$};
\\node at (2.35,1.65) {$4$};
\\node at (3.15,0.35) {$3$};
\\end{tikzpicture}
\\end{center}''')

        noidungcauhoi = ('''Đường thẳng $c$ cắt hai đường thẳng $a$ và $b$ tạo thành cặp góc so le trong $\\widehat{M_1}$ và $\\widehat{N_3}$ như hình vẽ. Biết hiệu số đo của góc $\\widehat{M_4}$ (kề bù với $\\widehat{M_1}$) và góc $\\widehat{N_3}$ bằng $%s^\\circ$. Khi $a // b$, số đo của góc $\\widehat{M_1}$ bằng bao nhiêu độ?
%s''' % (hieu, hinh_ve))
        
        loigiai = ('''Khi $a // b$, hai góc so le trong $\\widehat{M_1}$ và $\\widehat{N_3}$ bằng nhau: $\\widehat{M_1} = \\widehat{N_3}$.\\\\
Mặt khác, $\\widehat{M_4}$ và $\\widehat{M_1}$ là hai góc kề bù nên:\\\\
$\\widehat{M_4} + \\widehat{M_1} = 180^\\circ \\Rightarrow \\widehat{M_4} + \\widehat{N_3} = 180^\\circ$.\\\\
Theo đề bài, ta có hiệu số đo hai góc là:\\\\
$\\widehat{M_4} - \\widehat{N_3} = %s^\\circ$.\\\\
Suy ra:\\\\
$\\widehat{N_3} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\
Do đó $\\widehat{M_1} = \\widehat{N_3} = %s^\\circ$ (và góc kề bù $\\widehat{M_4} = %s^\\circ$).\\\\
Vậy số đo góc $\\widehat{M_1}$ bằng $%s^\\circ$.''' % (hieu, hieu, goc_nho, goc_nho, goc_lon, goc_nho))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
