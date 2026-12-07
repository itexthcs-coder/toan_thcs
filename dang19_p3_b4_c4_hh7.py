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
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    d = Decimal(str(val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang19_p3_b4_c4_hh7(self):
    # Dạng 19: Hai chiếc thang dựa tường
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        do_cao = random.choice([3.6, 4.2, 4.5, 4.8, 5.2, 5.6])
        goc_tuong = random.choice([25, 28, 30, 32, 35, 38, 40])
        goc_dat = 90 - goc_tuong
        dc_str = fmt_num(do_cao)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (H) at (1.6,0);\n'
            '\\coordinate (B) at (1.6,2.6);\n'
            '\\coordinate (A1) at (3.2,0);\n'
            '\\coordinate (H1) at (4.8,0);\n'
            '\\coordinate (B1) at (4.8,2.6);\n'
            '\\draw[line width=1pt] (A)--(H)--(B)--cycle (A1)--(H1)--(B1)--cycle;\n'
            '\\draw[line width=1pt] (1.6,0.25)--(1.35,0.25)--(1.35,0);\n'
            '\\draw[line width=1pt] (4.8,0.25)--(4.55,0.25)--(4.55,0);\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (A1) circle (1pt) node[below] {$A\'$};\n'
            '\\fill (H1) circle (1pt) node[below] {$H\'$};\n'
            '\\fill (B1) circle (1pt) node[above] {$B\'$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            'Hai chiếc thang cứu hỏa $AB$ và $A\'B\'$ có chiều dài bằng nhau được đặt dựa vào hai bức tường thẳng đứng ($BH \\perp AH$, $B\'H\' \\perp A\'H\'$). '
            'Chiếc thang thứ nhất chạm tường ở độ cao $BH = %s\\text{ m}$ và tạo với bức tường một góc $\\widehat{ABH} = %s^\\circ$. '
            'Chiếc thang thứ hai cũng chạm tường ở độ cao $B\'H\' = %s\\text{ m}$. Tính góc $\\widehat{B\'A\'H\'}$ tạo bởi chiếc thang thứ hai với mặt đất phẳng (đơn vị: độ).\n%s'
            % (dc_str, goc_tuong, dc_str, tikz)
        )
        
        loigiai = (
            'Xét hai tam giác vuông $\\triangle ABH$ (vuông tại $H$) và $\\triangle A\'B\'H\'$ (vuông tại $H\'$) có:\\\\\n'
            '\\begin{tabular}{|l|l|}\n'
            '\\hline\n'
            'Cạnh huyền & $AB = A\'B\'$ (hai thang dài bằng nhau) \\\\\n'
            '\\hline\n'
            'Cạnh góc vuông & $BH = B\'H\' = %s\\text{ m}$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\\\\\n'
            'Do đó $\\triangle ABH = \\triangle A\'B\'H\'$ (cạnh huyền - cạnh góc vuông), suy ra $\\widehat{A\'B\'H\'} = \\widehat{ABH} = %s^\\circ$ (hai góc tương ứng).\\\\\n'
            'Trong tam giác vuông $A\'B\'H\'$ vuông tại $H\'$, ta có: $\\widehat{B\'A\'H\'} = 90^\\circ - \\widehat{A\'B\'H\'} = 90^\\circ - %s^\\circ = %s^\\circ$.'
            % (dc_str, goc_tuong, goc_tuong, goc_dat)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % goc_dat
        
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
