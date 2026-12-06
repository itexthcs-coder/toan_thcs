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

def bt_dang20_p3_b2_c3_hh7(self):
    # Dạng 20 (Thực tế): Lắp đặt khung giá đỡ pin năng lượng mặt trời
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            x_tp = random.choice([12.5, 13.5, 14.5, 15.5, 16.5, 17.5, 18.5, 19.5])
            a1 = 4
            a2 = 2
            b1 = random.choice([-1.2, -1.4, -1.6, -1.8, 1.2, 1.4, 1.6, 1.8])
            goc = round(a1 * x_tp + b1, 1)
            b2 = round(goc - a2 * x_tp, 1)
            if 45 <= goc <= 80:
                break
        
        dau1 = '+' if b1 > 0 else '-'
        dau2 = '+' if b2 > 0 else '-'
        b1_str = str(abs(b1)).replace('.', ',')
        b2_str = str(abs(b2)).replace('.', ',')
        goc_str = str(goc).replace('.', ',')
        kq_str = str(x_tp).replace('.', ',')
        hang_so_str = str(round(b2 - b1, 1)).replace('.', ',')
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (P) at (2.8,2);
\\coordinate (Q) at (1.8,0);
\\draw[line width=1pt] (0,2) -- (5.2,2) node[above left] {Thanh ray trên};
\\draw[line width=1pt] (0,0) -- (5.2,0) node[below left] {Thanh ray dưới};
\\draw[line width=1pt] (3.3,3) node[right] {Thanh giằng} -- (1.3,-1);
\\fill (P) circle (1pt) node[above left] {$P$};
\\fill (Q) circle (1pt) node[below right] {$Q$};
\\end{tikzpicture}
\\end{center}''')

        noidungcauhoi = ('''Trên một khung giá đỡ nghiêng, hai thanh ray đỡ tấm pin năng lượng mặt trời phải được lắp song song với nhau. Kỹ thuật viên dùng thước đo góc điện tử gắn vào thanh giằng chéo nối hai thanh ray, đo được hai góc đồng vị lần lượt là $(%sx %s %s)^\\circ$ và $(%sx %s %s)^\\circ$. Tìm giá trị của $x$ để hai thanh ray đạt chuẩn song song.
%s''' % (a1, dau1, b1_str, a2, dau2, b2_str, hinh_ve))
        
        loigiai = ('''Để hai thanh ray đỡ tấm pin đạt chuẩn song song với nhau thì hai góc đồng vị tạo bởi thanh giằng chéo và hai thanh ray phải bằng nhau:\\\\
$%sx %s %s = %sx %s %s$\\\\
$%sx - %sx = %s %s %s$\\\\
$2x = %s$\\\\
$x = %s$.\\\\
Kiểm tra lại: Với $x = %s$, hai góc đồng vị đều có số đo bằng $%s^\\circ$ (thỏa mãn).\\\\
Vậy giá trị cần tìm là $x = %s$.''' % (a1, dau1, b1_str, a2, dau2, b2_str, a1, a2, ('-' + b2_str) if b2 < 0 else b2_str, '-' if b1 > 0 else '+', b1_str, hang_so_str, kq_str, kq_str, goc_str, kq_str))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
