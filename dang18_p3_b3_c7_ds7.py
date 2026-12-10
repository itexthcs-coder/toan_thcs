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

def bt_dang18_p3_b3_c7_ds7(self):
    # Dạng 18: Bài toán thực tế Vật lý - Chuyển động ca nô xuôi dòng và ngược dòng
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        v_water = random.choice([3, 4])
        t_down = Decimal('2')
        t_up = Decimal('2.5')
        x_ans = random.choice([16, 18, 20, 22, 24])
        
        # D1(x) = 2*(x + v_w) = 2x + 2*v_w
        # D2(x) = 2.5*(x - v_w) = 2.5x - 2.5*v_w
        # D1(x) - D2(x) = -0.5x + 4.5*v_w = dist_rem
        c0_diff = Decimal('4.5') * Decimal(v_water)
        dist_rem = c0_diff - Decimal('0.5') * Decimal(x_ans)
        
        str_tup = str(t_up).replace('.', ',')
        str_c0_up = str(t_up * Decimal(v_water)).replace('.', ',')
        str_c0_diff = str(c0_diff).replace('.', ',')
        str_dist = str(dist_rem).replace('.', ',')
        
        noidungcauhoi = ('''Một ca nô xuôi dòng từ bến $A$ đến bến $B$ với vận tốc khi nước yên lặng là $x\\text{ (km/h)}$ ($x > %s$), vận tốc dòng nước là $%s\\text{ km/h}$. Thời gian ca nô đi xuôi dòng là $2$ giờ, sau đó ca nô quay ngược dòng từ $B$ về $A$ trong $%s$ giờ. Gọi $D_1(x)$ và $D_2(x)$ lần lượt là các đa thức biểu thị quãng đường ca nô đi được lúc xuôi dòng và lúc ngược dòng. Biết khi hết $%s$ giờ ngược dòng thì ca nô còn cách bến $A$ một đoạn $D_1(x) - D_2(x) = %s\\text{ km}$. Tìm vận tốc $x\\text{ (km/h)}$ của ca nô khi nước yên lặng.'''
                         % (v_water, v_water, str_tup, str_tup, str_dist))
        
        loigiai = ('''Ta biểu diễn quãng đường đi được theo biến $x$:\\\\
- Vận tốc ca nô khi xuôi dòng là $x + %s\\text{ (km/h)}$, nên quãng đường xuôi dòng trong $2$ giờ là:\\\\
$D_1(x) = 2(x + %s) = 2x + %s\\text{ (km)}$.\\\\
- Vận tốc ca nô khi ngược dòng là $x - %s\\text{ (km/h)}$, nên quãng đường ngược dòng trong $%s$ giờ là:\\\\
$D_2(x) = %s(x - %s) = %sx - %s\\text{ (km)}$.\\\\
Hiệu quãng đường $D_1(x) - D_2(x)$ là:\\\\
$D_1(x) - D_2(x) = (2x + %s) - (%sx - %s) = 2x + %s - %sx + %s = -0,5x + %s$.\\\\
Theo đề bài, $D_1(x) - D_2(x) = %s$ nên ta có:\\\\
$-0,5x + %s = %s \\Leftrightarrow 0,5x = %s - %s = %s \\Leftrightarrow x = %s : 0,5 = %s$.\\\\
Vậy vận tốc của ca nô khi nước yên lặng là $x = %s\\text{ km/h}$.'''
                   % (v_water, v_water, 2 * v_water,
                      v_water, str_tup, str_tup, v_water, str_tup, str_c0_up,
                      2 * v_water, str_tup, str_c0_up, 2 * v_water, str_tup, str_c0_up, str_c0_diff,
                      str_dist,
                      str_c0_diff, str_dist, str_c0_diff, str_dist,
                      str(c0_diff - dist_rem).replace('.', ','),
                      str(c0_diff - dist_rem).replace('.', ','), x_ans, x_ans))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(x_ans)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
