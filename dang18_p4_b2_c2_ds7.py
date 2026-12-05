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

def bt_dang18_p4_b2_c2_ds7(self):
    # Dạng 18: Thiết kế hàng rào bao quanh khu vườn hình vuông chia thành 4 ô vuông nhỏ
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        canh = random.choice([16, 20, 24, 25, 30, 32])
        dien_tich = canh * canh
        cong_int = random.choice([15, 20, 25])
        cong_dec = Decimal(cong_int) / Decimal(10)
        cong_str = str(cong_dec).replace('.', ',')
        
        tong_6_canh = 6 * canh
        kq_dec = Decimal(tong_6_canh) - cong_dec
        kq_str = str(kq_dec).replace('.', ',')
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (3.2,0);\n'
            '\\coordinate (C) at (3.2,3.2);\n'
            '\\coordinate (D) at (0,3.2);\n'
            '\\coordinate (M) at (1.6,0);\n'
            '\\coordinate (N) at (3.2,1.6);\n'
            '\\coordinate (P) at (1.6,3.2);\n'
            '\\coordinate (Q) at (0,1.6);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (M)--(P) (Q)--(N);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (N) circle (1pt) node[right] {$N$};\n'
            '\\fill (P) circle (1pt) node[above] {$P$};\n'
            '\\fill (Q) circle (1pt) node[left] {$Q$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = ('''Bác Nam có một mảnh đất hình vuông $ABCD$ diện tích $%s\\text{ m}^2$. Bác muốn chia mảnh đất thành $4$ luống hoa hình vuông nhỏ bằng nhau và rào lưới thép xung quanh toàn bộ mảnh đất lớn cũng như các đường ngăn cách $MP$, $QN$ giữa các luống hoa (như hình vẽ). Tính tổng chiều dài lưới thép bác Nam cần mua (biết cổng ra vào rộng $%s\\text{ m}$ không cần rào).%s''' % (
            dien_tich, cong_str, tikz_hinh
        ))
        
        loigiai = ('''Gọi độ dài cạnh của mảnh đất hình vuông lớn $ABCD$ là $a$ (m) ($a > 0$).\\
Vì mảnh đất có diện tích $%s\\text{ m}^2$ nên ta có $a^2 = %s$, suy ra:
$$a = \\sqrt{%s} = %s \\text{ (m)}$$
Quan sát sơ đồ chia khu vườn thành $4$ luống hoa hình vuông nhỏ bằng nhau, hệ thống hàng rào gồm:\\
- $4$ cạnh bao quanh mảnh đất hình vuông lớn $ABCD$, mỗi cạnh dài $%s\\text{ m}$.\\
- $2$ đường rào ngăn cách ở chính giữa là $MP$ và $QN$, mỗi đường cũng có độ dài bằng cạnh hình vuông lớn là $%s\\text{ m}$.\\
Tổng độ dài các đoạn rào nếu chưa trừ cổng ra vào là:
$$(4 + 2) \\cdot %s = 6 \\cdot %s = %s \\text{ (m)}$$
Vì cổng ra vào rộng $%s\\text{ m}$ không cần rào nên tổng chiều dài lưới thép bác Nam cần mua là:
$$%s - %s = %s \\text{ (m)}$$
Vậy bác Nam cần mua $%s\\text{ m}$ lưới thép.''' % (
            dien_tich, dien_tich,
            dien_tich, canh,
            canh,
            canh,
            canh, canh, tong_6_canh,
            cong_str,
            tong_6_canh, cong_str, kq_str,
            kq_str
        ))
        
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
