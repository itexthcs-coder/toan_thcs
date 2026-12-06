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

def bt_dang20_p1_b4_c3_hh7(self):
    # Dạng 20: Ứng dụng suy luận tính số đo góc trong hình thang vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        he_so = random.choice([2, 3, 4, 5])
        goc_C = 180 // (he_so + 1)
        goc_B = he_so * goc_C
        
        du = ['$%s^\\circ$' % goc_B]
        da = random.choice(du)
        
        nhieu = [goc_C, 90, 180 - goc_C // 2, 180]
        nhieu = list(dict.fromkeys([x for x in nhieu if x != goc_B]))
        
        das1 = '$%s^\\circ$' % nhieu[0]
        das2 = '$%s^\\circ$' % nhieu[1]
        das3 = '$%s^\\circ$' % nhieu[2]
        
        hinh_tikz = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (D) at (0,0);
\\coordinate (C) at (3.5,0);
\\coordinate (A) at (0,1.8);
\\coordinate (B) at (2.2,1.8);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;
\\draw[line width=1pt] (0,1.6)--(0.2,1.6)--(0.2,1.8);
\\draw[line width=1pt] (0,0.2)--(0.2,0.2)--(0.2,0);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[above right] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[below left] {$D$};
\\end{tikzpicture}
\\end{center}''')
        
        bang_tom_tat = ('''\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
\\textbf{Góc} & $\\widehat{A}$ & $\\widehat{D}$ & Quan hệ $\\widehat{B}$ và $\\widehat{C}$ \\\\
\\hline
\\textbf{Số đo / Điều kiện} & $90^\\circ$ & $90^\\circ$ & $\\widehat{B} = %s\\widehat{C}$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % he_so)
        
        noidungcauhoi = ('''Cho hình thang $ABCD$ có cạnh bên $AD$ vuông góc với hai đáy $AB$ và $CD$. Biết số đo góc ở đỉnh $B$ gấp $%s$ lần số đo góc ở đỉnh $C$ (như hình vẽ và bảng tóm tắt dưới đây). %s %s Số đo của góc $B$ bằng bao nhiêu?''' % (he_so, hinh_tikz, bang_tom_tat))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Vì $AD \\perp AB$ và $AD \\perp CD$ (giả thiết) nên hai đường thẳng phân biệt $AB$ và $CD$ cùng vuông góc với đường thẳng $AD$.\\
Suy ra $AB // CD$.\\
Đường thẳng $BC$ cắt hai đường thẳng song song $AB$ và $CD$ nên hai góc trong cùng phía $\\widehat{B}$ và $\\widehat{C}$ bù nhau, tức là:\\
$\\widehat{B} + \\widehat{C} = 180^\\circ$.\\
Mà theo giả thiết, số đo góc $B$ gấp $%s$ lần số đo góc $C$ nên $\\widehat{B} = %s\\widehat{C}$.\\
Thay $\\widehat{B} = %s\\widehat{C}$ vào đẳng thức trên, ta được:\\
$%s\\widehat{C} + \\widehat{C} = 180^\\circ$, suy ra $%s\\widehat{C} = 180^\\circ$, do đó $\\widehat{C} = \\frac{180^\\circ}{%s} = %s^\\circ$.\\
Từ đó tính được số đo góc $B$ là: $\\widehat{B} = %s \\cdot %s^\\circ = %s^\\circ$.\\
Vậy số đo của góc $B$ là $%s^\\circ$.''' % (he_so, he_so, he_so, he_so, he_so + 1, he_so + 1, goc_C, he_so, goc_C, goc_B, goc_B))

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
