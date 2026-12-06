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

def bt_dang12_p3_b2_c3_hh7(self):
    # Dạng 12: Ứng dụng kĩ thuật vẽ hình bằng êke và tính tổng các góc bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_eke = random.choice([30, 60])
        loai_goc = random.choice(['nhọn', 'tù'])
        if loai_goc == 'nhọn':
            goc_tinh = goc_eke
        else:
            goc_tinh = 180 - goc_eke
        tong_4_goc = 4 * goc_tinh
        kq_str = str(tong_4_goc)
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (1.5,0);
\\coordinate (A) at (2.8,2.25);
\\coordinate (a1) at (0,0);
\\coordinate (a2) at (5,0);
\\coordinate (d1) at (0.5,2.25);
\\coordinate (d2) at (5,2.25);
\\coordinate (c1) at (1.0,-0.86);
\\coordinate (c2) at (3.4,3.29);
\\draw[line width=1pt] (a1) node[below right] {$a$} -- (a2);
\\draw[line width=1pt] (d1) node[above right] {$d$} -- (d2);
\\draw[line width=1pt] (c1) -- (c2);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[below right] {$B$};
\\end{tikzpicture}
\\end{center}''')

        noidungcauhoi = ('''Vẽ đường thẳng $d$ đi qua điểm $A$ nằm ngoài đường thẳng $a$ bằng cách sử dụng góc nhọn $%s^\\circ$ của chiếc êke đặt trượt dọc theo đường thẳng $a$ (như cách vẽ trong Thực hành 1) để tạo cặp góc đồng vị bằng nhau. Sau khi kéo dài đường thẳng cát tuyến qua cạnh êke, người ta tính tổng số đo của tất cả $4$ góc %s được tạo thành tại hai giao điểm $A$ và $B$. Tổng đó bằng bao nhiêu độ?
%s''' % (goc_eke, loai_goc, hinh_ve))
        
        if loai_goc == 'nhọn':
            giai_thich_goc = '''Khi dùng góc $%s^\\circ$ của êke trượt dọc theo đường thẳng $a$, ta tạo được cặp góc đồng vị bằng nhau và cùng bằng $%s^\\circ$ (đây là hai góc nhọn).\\\\
Hai góc đối đỉnh với hai góc này cũng có số đo bằng $%s^\\circ$.''' % (goc_eke, goc_eke, goc_eke)
        else:
            giai_thich_goc = '''Khi dùng góc $%s^\\circ$ của êke trượt dọc theo đường thẳng $a$, ta tạo được cặp góc đồng vị nhọn bằng nhau và cùng bằng $%s^\\circ$.\\\\
Mỗi góc tù kề bù với góc nhọn $%s^\\circ$ sẽ có số đo bằng: $180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Có tất cả $4$ góc tù tại hai đỉnh $A$ và $B$ (gồm hai cặp góc đối đỉnh) đều bằng $%s^\\circ$.''' % (goc_eke, goc_eke, goc_eke, goc_eke, goc_tinh, goc_tinh)
            
        loigiai = ('''%s\\\\
Do đó, tổng số đo của $4$ góc %s được tạo thành là:\\\\
$4 \\cdot %s^\\circ = %s^\\circ$.\\\\
Vậy tổng cần tìm bằng $%s^\\circ$.''' % (giai_thich_goc, loai_goc, goc_tinh, tong_4_goc, tong_4_goc))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
