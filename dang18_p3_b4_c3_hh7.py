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

def bt_dang18_p3_b4_c3_hh7(self):
    # Dạng 18 (Ứng dụng thực tế): Vận dụng tính chất hai đường thẳng vuông góc trong hệ gương phẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g1 = random.randint(25, 65)
        g2 = 90 - g1
        kq_str = str(g2)

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (4,0);\n"
            "\\coordinate (G1) at (0,0);\n"
            "\\coordinate (G2) at (4,3.2);\n"
            "\\coordinate (A) at (1.8,0);\n"
            "\\coordinate (B) at (4,1.6);\n"
            "\\coordinate (S) at (0.4,1.1);\n"
            "\\coordinate (R) at (1.5,3.1);\n"
            "\\draw[line width=1pt] (G1)--(O)--(G2);\n"
            "\\draw[line width=1pt] (S)--(A)--(B)--(R);\n"
            "\\draw[line width=1pt] (3.75,0)--(3.75,0.25)--(4,0.25);\n"
            "\\fill (O) circle (1pt) node[below right] {$O$};\n"
            "\\fill (A) circle (1pt) node[below] {$A$};\n"
            "\\fill (B) circle (1pt) node[right] {$B$};\n"
            "\\node[below] at (0.8,0) {Gương $1$};\n"
            "\\node[right] at (4,2.8) {Gương $2$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Một tia sáng chiếu tới gương phẳng thứ nhất đặt nằm ngang tại $A$, phản xạ theo phương $AB$ hợp với mặt gương thứ nhất một góc $\\widehat{OAB} = %s^\\circ$ "
            "rồi chiếu tới gương phẳng thứ hai đặt thẳng đứng tại $B$ vuông góc với gương thứ nhất tại $O$. "
            "Biết theo định luật phản xạ ánh sáng, góc tạo bởi tia phản xạ rời khỏi gương thứ hai với mặt gương thứ hai bằng góc $\\widehat{OBA}$. "
            "Tính số đo góc nhọn tạo bởi tia phản xạ cuối cùng với mặt gương thứ hai (theo đơn vị độ).\n%s"
            % (g1, hinh_ve)
        )

        loigiai = (
            "Vì hai gương phẳng vuông góc với nhau tại $O$ nên tam giác $AOB$ vuông tại $O$ ($\\widehat{AOB} = 90^\\circ$).\\\\*"
            "Trong tam giác vuông $AOB$, tổng hai góc nhọn bằng $90^\\circ$ nên:\\\\*"
            "$\\widehat{OAB} + \\widehat{OBA} = 90^\\circ \\Rightarrow \\widehat{OBA} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Theo định luật phản xạ ánh sáng, góc nhọn tạo bởi tia phản xạ cuối cùng với mặt gương thứ hai bằng $\\widehat{OBA}$, do đó bằng $%s^\\circ$."
            % (g1, g2, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
