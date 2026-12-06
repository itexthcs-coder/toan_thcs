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

def bt_dang15_p1_b4_c3_hh7(self):
    # Dạng 15: Sắp xếp thứ tự các bước chứng minh
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        du = ['$2 \\rightarrow 1 \\rightarrow 3 \\rightarrow 4$']
        da = random.choice(du)
        
        s = [
            '$1 \\rightarrow 2 \\rightarrow 3 \\rightarrow 4$',
            '$3 \\rightarrow 2 \\rightarrow 4 \\rightarrow 1$',
            '$2 \\rightarrow 3 \\rightarrow 1 \\rightarrow 4$'
        ]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        hinh_tikz = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (X) at (-2.5,0);
\\coordinate (Z) at (2.5,0);
\\coordinate (Y) at (0.8,1.8);
\\coordinate (U) at (-1.1,1.6);
\\coordinate (V) at (1.8,1.1);
\\draw[line width=1pt] (X)--(Z);
\\draw[line width=1pt] (O)--(Y) node[above] {$y$};
\\draw[line width=1pt] (O)--(U) node[above left] {$u$};
\\draw[line width=1pt] (O)--(V) node[above right] {$v$};
\\node[left] at (X) {$x$};
\\node[right] at (Z) {$z$};
\\fill (O) circle (1pt) node[below] {$O$};
\\end{tikzpicture}
\\end{center}''')
        
        noidungcauhoi = ('''Cho các bước chứng minh định lí: "Góc tạo bởi hai tia phân giác của hai góc kề bù là một góc vuông" (với $\\widehat{xOy}, \\widehat{yOz}$ kề bù; $Ou, Ov$ lần lượt là tia phân giác của $\\widehat{xOy}, \\widehat{yOz}$):%s
(1) Cộng vế theo vế ta được: $\\widehat{uOy} + \\widehat{yOv} = \\frac{1}{2}(\\widehat{xOy} + \\widehat{yOz})$.\\
(2) Vì $Ou$ là tia phân giác của $\\widehat{xOy}$ nên $\\widehat{uOy} = \\frac{1}{2}\\widehat{xOy}$; vì $Ov$ là tia phân giác của $\\widehat{yOz}$ nên $\\widehat{yOv} = \\frac{1}{2}\\widehat{yOz}$.\\
(3) Mà $\\widehat{xOy} + \\widehat{yOz} = 180^\\circ$ (hai góc kề bù) và $\\widehat{uOy} + \\widehat{yOv} = \\widehat{uOv}$.\\
(4) Suy ra $\\widehat{uOv} = \\frac{1}{2} \\cdot 180^\\circ = 90^\\circ$, hay $\\widehat{uOv}$ là góc vuông.\\
Thứ tự sắp xếp đúng để tạo thành một bài chứng minh logic là''' % hinh_tikz)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Để chứng minh định lí một cách chặt chẽ, ta thực hiện theo trình tự logic sau:\\
- Trước tiên, khai thác giả thiết tia phân giác để biểu diễn từng góc nhỏ theo góc lớn: bước (2).\\
- Tiếp theo, cộng hai đẳng thức vừa tìm được để tạo tổng hai góc: bước (1).\\
- Sau đó, sử dụng giả thiết hai góc kề bù có tổng bằng $180^\\circ$ và quan hệ cộng góc để thay thế vào biểu thức: bước (3).\\
- Cuối cùng, tính ra kết quả $\\widehat{uOv} = 90^\\circ$ và kết luận: bước (4).\\
Vậy thứ tự đúng là: $2 \\rightarrow 1 \\rightarrow 3 \\rightarrow 4$.''')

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
