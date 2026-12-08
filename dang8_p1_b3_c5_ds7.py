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

def bt_dang8_p1_b3_c5_ds7(self):
    # Dạng 8: Nhận diện ý nghĩa chú giải trong biểu đồ đa tuyến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a_vals = random.sample(range(8, 22, 2), 4)
        b_vals = random.sample(range(10, 26, 2), 4)
        idx_hoi = random.randint(0, 3)
        n_hoi = idx_hoi + 1
        while a_vals[idx_hoi] == b_vals[idx_hoi]:
            b_vals = random.sample(range(10, 26, 2), 4)
        va = a_vals[idx_hoi]
        vb = b_vals[idx_hoi]
        
        ya = [round(v / 8.0, 2) for v in a_vals]
        yb = [round(v / 8.0, 2) for v in b_vals]
        
        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt, ->] (0,0) -- (5,0) node[below] {$n$};
\\draw[line width=1pt, ->] (0,0) -- (0,3.6) node[left] {Giá trị};
\\coordinate (A1) at (1,%s);
\\coordinate (A2) at (2,%s);
\\coordinate (A3) at (3,%s);
\\coordinate (A4) at (4,%s);
\\draw[line width=1pt] (A1)--(A2)--(A3)--(A4);
\\fill (A1) circle (1pt);
\\fill (A2) circle (1pt);
\\fill (A3) circle (1pt);
\\fill (A4) circle (1pt);
\\coordinate (B1) at (1,%s);
\\coordinate (B2) at (2,%s);
\\coordinate (B3) at (3,%s);
\\coordinate (B4) at (4,%s);
\\draw[line width=1pt, dashed] (B1)--(B2)--(B3)--(B4);
\\fill (B1) circle (1pt);
\\fill (B2) circle (1pt);
\\fill (B3) circle (1pt);
\\fill (B4) circle (1pt);
\\node[above] at (%s,%s) {$%s$};
\\node[above] at (%s,%s) {$%s$};
\\foreach \\x in {1,2,3,4} {
    \\draw[line width=1pt] (\\x,-0.08) -- (\\x,0.08) node[below=4pt] {$\\x$};
}
\\draw[line width=1pt] (4.8,2.8) -- (5.4,2.8) node[right] {Dãy $(a_n)$};
\\draw[line width=1pt, dashed] (4.8,2.2) -- (5.4,2.2) node[right] {Dãy $(b_n)$};
\\end{tikzpicture}
\\end{center}''' % (ya[0], ya[1], ya[2], ya[3], yb[0], yb[1], yb[2], yb[3],
                      n_hoi, ya[idx_hoi], va, n_hoi, yb[idx_hoi], vb))

        du = ['$a_{%s} = %s$ và $b_{%s} = %s$' % (n_hoi, va, n_hoi, vb)]
        da = random.choice(du)
        s = [
            '$a_{%s} = %s$ và $b_{%s} = %s$' % (n_hoi, vb, n_hoi, va),
            '$a_{%s} = %s$ và $b_{%s} = %s$' % (n_hoi, n_hoi, n_hoi, va),
            '$a_{%s} = %s$ và $b_{%s} = %s$' % (n_hoi, vb, n_hoi, n_hoi)
        ]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Trên cùng một hệ trục tọa độ, người ta vẽ hai đường biểu diễn đoạn thẳng: đường nét liền biểu diễn dãy số $(a_n)$ và đường nét đứt biểu diễn dãy số $(b_n)$ với $n \\in \\{1; 2; 3; 4\\}$ như hình vẽ.%s Tại $n = %s$, điểm trên đường nét liền có giá trị $%s$, điểm trên đường nét đứt có giá trị $%s$. Khẳng định nào sau đây đúng?''' % (
            tikz_code, n_hoi, va, vb
        ))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Dựa vào bảng chú giải của biểu đồ:\\\\
- Đường nét liền biểu diễn dãy số $(a_n)$. Tại $n = %s$, điểm trên đường nét liền có giá trị $%s$ nên $a_{%s} = %s$.\\\\
- Đường nét đứt biểu diễn dãy số $(b_n)$. Tại $n = %s$, điểm trên đường nét đứt có giá trị $%s$ nên $b_{%s} = %s$.\\\\
Vậy $a_{%s} = %s$ và $b_{%s} = %s$.''' % (
            n_hoi, va, n_hoi, va, n_hoi, vb, n_hoi, vb, n_hoi, va, n_hoi, vb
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
