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

def bt_dang8_p2_b1_c3_hh7(self):
    # Dạng 8: Nhận diện điều kiện tia nằm giữa và tia phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        xoy = random.choice([80, 90, 100, 110, 120, 130])
        xoz = xoy // 2
        yoz_khac_phia = xoy + xoz
        
        noidungcauhoi = (
            "Cho góc $\\widehat{xOy} = %s^\\circ$. Tia $Oz$ thỏa mãn $\\widehat{xOz} = %s^\\circ$."
            % (xoy, xoz)
        )
        
        da_a_d = "\\True Tia $Oz$ chưa chắc là tia phân giác của góc $\\widehat{xOy}$"
        da_a_s = "Tia $Oz$ chắc chắn là tia phân giác của góc $\\widehat{xOy}$"
        lg_a = (
            "Để tia $Oz$ là tia phân giác của góc $\\widehat{xOy}$ cần có hai điều kiện: tia $Oz$ nằm giữa hai tia $Ox, Oy$ và $\\widehat{xOz} = \\widehat{yOz}$. Đề bài chưa cho điều kiện tia $Oz$ nằm giữa hai tia $Ox, Oy$ nên tia $Oz$ chưa chắc là tia phân giác của $\\widehat{xOy}$."
        )
        
        da_b_d = "\\True Nếu tia $Oz$ nằm giữa hai tia $Ox$ và $Oy$ thì $\\widehat{yOz} = %s^\\circ$" % xoz
        da_b_s = "Nếu tia $Oz$ nằm giữa hai tia $Ox$ và $Oy$ thì $\\widehat{yOz} = %s^\\circ$" % xoy
        lg_b = (
            "Nếu tia $Oz$ nằm giữa hai tia $Ox$ và $Oy$ thì $\\widehat{xOz} + \\widehat{yOz} = \\widehat{xOy} \\Rightarrow \\widehat{yOz} = %s^\\circ - %s^\\circ = %s^\\circ$."
            % (xoy, xoz, xoz)
        )
        
        da_c_d = "\\True Nếu tia $Oz$ và tia $Oy$ nằm khác phía đối với đường thẳng chứa tia $Ox$ thì $\\widehat{yOz} = %s^\\circ$" % yoz_khac_phia
        da_c_s = "Nếu tia $Oz$ và tia $Oy$ nằm khác phía đối với đường thẳng chứa tia $Ox$ thì $\\widehat{yOz} = %s^\\circ$" % xoz
        lg_c = (
            "Nếu tia $Oz$ và tia $Oy$ nằm khác phía đối với đường thẳng chứa tia $Ox$ thì tia $Ox$ nằm giữa hai tia $Oy$ và $Oz$, suy ra $\\widehat{yOz} = \\widehat{yOx} + \\widehat{xOz} = %s^\\circ + %s^\\circ = %s^\\circ$."
            % (xoy, xoz, yoz_khac_phia)
        )
        
        da_d_d = "\\True Có hai tia $Oz$ phân biệt thỏa mãn $\\widehat{xOz} = %s^\\circ$" % xoz
        da_d_s = "Chỉ có duy nhất một tia $Oz$ thỏa mãn $\\widehat{xOz} = %s^\\circ$" % xoz
        lg_d = (
            "Trên mỗi nửa mặt phẳng bờ chứa đường thẳng $Ox$, ta đều vẽ được một tia $Oz$ tạo với tia $Ox$ một góc bằng $%s^\\circ$, do đó có tất cả hai tia $Oz$ phân biệt thỏa mãn bài toán."
            % xoz
        )
        
        while True:
            chon_a = random.choice([da_a_d, da_a_s])
            chon_b = random.choice([da_b_d, da_b_s])
            chon_c = random.choice([da_c_d, da_c_s])
            chon_d = random.choice([da_d_d, da_d_s])
            if 1 <= sum("\\True" in x for x in [chon_a, chon_b, chon_c, chon_d]) <= 3:
                break

    content = (
        "\\begin{minipage}{\\textwidth}\n"
        "\\begin{ex}\n" +
        str(noidungcauhoi) + "\n"
        "\\choiceTFn\n"
        "{" + str(chon_a) + "}\n"
        "{" + str(chon_b) + "}\n"
        "{" + str(chon_c) + "}\n"
        "{" + str(chon_d) + "}\n"
        "\\loigiai{\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item " + str(lg_a) + "\n"
        "\\item " + str(lg_b) + "\n"
        "\\item " + str(lg_c) + "\n"
        "\\item " + str(lg_d) + "\n"
        "\\end{enumEX}}\n"
        "\\end{ex}\n\\end{minipage}\n\n"
    )
    return content
