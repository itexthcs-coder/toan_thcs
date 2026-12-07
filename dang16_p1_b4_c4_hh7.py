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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang16_p1_b4_c4_hh7(self):
    # Dạng 16: Khai thác tính chất bán kính đường tròn (Luyện tập 3)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        r_val = randint(4, 15)
        
        da_text = "$3$ cặp"
        s_pool = ["$1$ cặp", "$2$ cặp", "$4$ cặp"]
        
        du = [da_text]
        da = random.choice(du)
        
        tikz_code = ('''\\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (O) at (0,0);
        \\draw[line width=1pt] (O) circle (2);
        \\coordinate (A) at (110:2);
        \\coordinate (B) at (200:2);
        \\coordinate (C) at (-20:2);
        \\coordinate (M) at ($(B)!0.5!(C)$);
        \\coordinate (N) at ($(A)!0.5!(C)$);
        \\coordinate (P) at ($(A)!0.5!(B)$);
        \\draw[line width=1pt] (A)--(B)--(C)--cycle;
        \\draw[line width=1pt] (O)--(A) (O)--(B) (O)--(C);
        \\draw[line width=1pt] (O)--(M) (O)--(N) (O)--(P);
        \\fill (O) circle (1pt) node[below left] {$O$};
        \\fill (A) circle (1pt) node[above] {$A$};
        \\fill (B) circle (1pt) node[left] {$B$};
        \\fill (C) circle (1pt) node[right] {$C$};
        \\fill (M) circle (1pt) node[below] {$M$};
        \\fill (N) circle (1pt) node[above right] {$N$};
        \\fill (P) circle (1pt) node[above left] {$P$};
        \\end{tikzpicture}
        \\end{center}''')
        
        noidungcauhoi = ('''Cho ba điểm $A, B, C$ cùng nằm trên đường tròn tâm $O$ bán kính $R = %s\\text{ cm}$. Kẻ $OM \\perp BC$ tại $M$, $ON \\perp AC$ tại $N$, $OP \\perp AB$ tại $P$ (như hình vẽ). Trong hình có bao nhiêu cặp tam giác vuông có chung một cạnh góc vuông và bằng nhau? %s'''
                         % (r_val, tikz_code))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(s_pool[0])
        da_s2 = str(s_pool[1])
        da_s3 = str(s_pool[2])
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Vì $A, B, C$ cùng nằm trên đường tròn tâm $O$ bán kính $R = %s\\text{ cm}$ nên $OA = OB = OC = %s\\text{ cm}$. \\*
        Xét các cặp tam giác vuông: \\*
        1) $\\Delta OMB$ và $\\Delta OMC$ (vuông tại $M$) có $OB = OC$ và $OM$ chung $\\Rightarrow \\Delta OMB = \\Delta OMC$ (cạnh huyền -- cạnh góc vuông). \\*
        2) $\\Delta ONA$ và $\\Delta ONC$ (vuông tại $N$) có $OA = OC$ và $ON$ chung $\\Rightarrow \\Delta ONA = \\Delta ONC$ (cạnh huyền -- cạnh góc vuông). \\*
        3) $\\Delta OPA$ và $\\Delta OPB$ (vuông tại $P$) có $OA = OB$ và $OP$ chung $\\Rightarrow \\Delta OPA = \\Delta OPB$ (cạnh huyền -- cạnh góc vuông). \\*
        Vậy có tất cả $3$ cặp tam giác vuông thỏa mãn.''' % (r_val, r_val))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
