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

def bt_dang14_p1_b3_c5_ds7(self):
    # Dạng 14: Dựa vào độ dốc để tìm khoảng thời gian giảm mạnh nhất
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        v1 = random.randint(80, 95)
        dec = random.sample([4, 7, 11, 16, 19], 4)
        v2 = v1 - dec[0]
        v3 = v2 - dec[1]
        v4 = v3 - dec[2]
        v5 = v4 - dec[3]
        vals = [v1, v2, v3, v4, v5]
        
        max_dec = max(dec)
        idx_max = dec.index(max_dec)
        
        y_coords = [round((v - 20) / 22.0, 2) for v in vals]
        
        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt, ->] (0,0) -- (6,0) node[below] {Thời điểm};
\\draw[line width=1pt, ->] (0,0) -- (0,3.8) node[left] {$Q$};
\\coordinate (P1) at (1,%s);
\\coordinate (P2) at (2,%s);
\\coordinate (P3) at (3,%s);
\\coordinate (P4) at (4,%s);
\\coordinate (P5) at (5,%s);
\\draw[line width=1pt] (P1)--(P2)--(P3)--(P4)--(P5);
\\fill (P1) circle (1pt) node[above] {$%s$};
\\fill (P2) circle (1pt) node[above] {$%s$};
\\fill (P3) circle (1pt) node[above] {$%s$};
\\fill (P4) circle (1pt) node[above] {$%s$};
\\fill (P5) circle (1pt) node[above] {$%s$};
\\foreach \\x in {1,2,3,4,5} {
    \\draw[line width=1pt] (\\x,-0.08) -- (\\x,0.08) node[below=4pt] {$\\x$};
}
\\end{tikzpicture}
\\end{center}''' % (y_coords[0], y_coords[1], y_coords[2], y_coords[3], y_coords[4],
                      vals[0], vals[1], vals[2], vals[3], vals[4]))

        ten_doan = [
            'Đoạn nối điểm thứ nhất và điểm thứ hai',
            'Đoạn nối điểm thứ hai và điểm thứ ba',
            'Đoạn nối điểm thứ ba và điểm thứ tư',
            'Đoạn nối điểm thứ tư và điểm thứ năm'
        ]
        
        du = [ten_doan[idx_max]]
        da = random.choice(du)
        s = [ten_doan[i] for i in range(4) if i != idx_max]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Một biểu đồ đoạn thẳng ghi lại giá trị của đại lượng $Q$ tại $5$ thời điểm liên tiếp như hình dưới:%s Đoạn thẳng nào trên biểu đồ có độ dốc đi xuống mạnh nhất?''' % tikz_code)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Độ dốc đi xuống của đoạn thẳng phản ánh tốc độ giảm của đại lượng $Q$ giữa hai thời điểm liên tiếp:\\\\
- Từ thời điểm $1$ đến $2$ giảm: $%s - %s = %s$.\\\\
- Từ thời điểm $2$ đến $3$ giảm: $%s - %s = %s$.\\\\
- Từ thời điểm $3$ đến $4$ giảm: $%s - %s = %s$.\\\\
- Từ thời điểm $4$ đến $5$ giảm: $%s - %s = %s$.\\\\
Vì mức giảm $%s$ là lớn nhất nên %s có độ dốc đi xuống mạnh nhất.''' % (
            v1, v2, dec[0],
            v2, v3, dec[1],
            v3, v4, dec[2],
            v4, v5, dec[3],
            max_dec, ten_doan[idx_max].lower()
        ))

    # Xuất câu trắc nghiệm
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
